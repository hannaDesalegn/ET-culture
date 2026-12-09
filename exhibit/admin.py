from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.contrib.auth.models import Group, Permission, User
from django.db.models import Count
from django.utils.html import format_html

from .models import Contest, MediaItem, Nominee

from django.urls import reverse


class EditDeleteLinks:
    """Plain Edit and Delete links on every row, so nobody has to find the Action menu."""

    @admin.display(description="")
    def row_links(self, obj):
        meta = obj._meta
        edit = reverse(f"admin:{meta.app_label}_{meta.model_name}_change", args=[obj.pk])
        delete = reverse(f"admin:{meta.app_label}_{meta.model_name}_delete", args=[obj.pk])
        return format_html('<a href="{}">Edit</a> <a href="{}" style="color:#8e2c3a;margin-left:12px">Delete</a>', edit, delete)




@admin.action(description="Approve selected")
def approve(modeladmin, request, queryset):
    queryset.update(status=MediaItem.APPROVED)


@admin.action(description="Reject selected")
def reject(modeladmin, request, queryset):
    queryset.update(status=MediaItem.REJECTED)


@admin.register(MediaItem)
class MediaItemAdmin(EditDeleteLinks, admin.ModelAdmin):
    list_display = ["preview", "title", "artist", "status", "row_links"]
    list_display_links = ["preview", "title"]
    list_filter = ["status", "kind"]
    list_editable = ["status"]
    search_fields = ["title", "artist", "description"]
    filter_horizontal = ["themes"]
    actions = [approve, reject]

    @admin.display(description="")
    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:48px;border-radius:4px">', obj.image.url)
        return ""


@admin.register(Contest)
class ContestAdmin(admin.ModelAdmin):
    """There is only one contest, so skip the list and open its form (easy on a phone)."""

    fields = ["voting_open", "nominations_open", "show_counts", "title", "intro"]

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        from django.shortcuts import redirect
        return redirect("admin:exhibit_contest_change", Contest.current().pk)

    def response_change(self, request, obj):
        from django.contrib import messages
        from django.shortcuts import redirect
        state = "open" if obj.voting_open else "closed"
        messages.success(request, f"Saved. Voting is now {state}.")
        return redirect("admin:exhibit_contest_change", obj.pk)


@admin.action(description="Approve selected nominees")
def approve_nominees(modeladmin, request, queryset):
    queryset.update(status=Nominee.APPROVED)


@admin.action(description="Reject selected nominees")
def reject_nominees(modeladmin, request, queryset):
    queryset.update(status=Nominee.REJECTED)


@admin.register(Nominee)
class NomineeAdmin(EditDeleteLinks, admin.ModelAdmin):
    list_display = ["preview", "name", "status", "votes_count", "row_links"]
    list_display_links = ["preview", "name"]
    fields = ["photo_large", "name", "photo", "outfit", "culture", "status", "consent", "nominated_by", "contact"]
    readonly_fields = ["photo_large"]

    @admin.display(description="Current photo")
    def photo_large(self, obj):
        if obj and obj.photo:
            return format_html('<img src="{}" style="max-height:260px;border-radius:8px">', obj.photo.url)
        return "No photo yet"
    list_filter = ["status"]
    list_editable = ["status"]
    search_fields = ["name", "outfit", "nominated_by"]
    actions = [approve_nominees, reject_nominees]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(n_votes=Count("votes"))

    @admin.display(description="Votes", ordering="n_votes")
    def votes_count(self, obj):
        return obj.n_votes

    @admin.display(description="")
    def preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:64px;border-radius:4px">', obj.photo.url)
        return ""


# Coordinators only need the contest, nominees, submissions and user logins.
# Cultures, families, branches and themes come from code (seed_cultures).
admin.site.unregister(Group)
admin.site.enable_nav_sidebar = False  # the home page already lists the three sections


# Coordinators -------------------------------------------------------------
# One checkbox instead of Django's long permission list. Coordinators can run
# the contest and approve nominees and art; only superusers manage users.

COORDINATORS = "Coordinators"
COORDINATOR_PERMS = [
    "view_contest", "change_contest",
    "view_nominee", "change_nominee", "delete_nominee",
    "view_mediaitem", "change_mediaitem", "delete_mediaitem",
]


def coordinator_group():
    group, _ = Group.objects.get_or_create(name=COORDINATORS)
    group.permissions.set(Permission.objects.filter(
        content_type__app_label="exhibit", codename__in=COORDINATOR_PERMS))
    return group


COORDINATOR_HELP = "Can open and close voting and approve nominees and art. Cannot add users."


class CoordinatorCreationForm(UserCreationForm):
    coordinator = forms.BooleanField(required=False, initial=True, help_text=COORDINATOR_HELP)


class CoordinatorChangeForm(UserChangeForm):
    coordinator = forms.BooleanField(required=False, help_text=COORDINATOR_HELP)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["coordinator"].initial = self.instance.groups.filter(name=COORDINATORS).exists()


admin.site.unregister(User)


@admin.register(User)
class CoordinatorAdmin(UserAdmin):
    add_form = CoordinatorCreationForm
    form = CoordinatorChangeForm
    add_fieldsets = ((None, {"fields": ("username", "password1", "password2", "coordinator")}),)
    fieldsets = ((None, {"fields": ("username", "password", "coordinator", "is_active")}),)
    list_display = ["username", "role", "is_active", "last_login"]
    list_filter = []
    filter_horizontal = []

    @admin.display(description="Role")
    def role(self, obj):
        if obj.is_superuser:
            return "Owner"
        return "Coordinator" if obj.groups.filter(name=COORDINATORS).exists() else "No access"

    def save_model(self, request, obj, form, change):
        is_coord = form.cleaned_data.get("coordinator")
        if not obj.is_superuser:
            obj.is_staff = bool(is_coord)
        super().save_model(request, obj, form, change)
        group = coordinator_group()
        if is_coord:
            obj.groups.add(group)
        else:
            obj.groups.remove(group)
