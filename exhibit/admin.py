from django.contrib import admin
from django.utils.html import format_html

from django.db.models import Count

from django.contrib.auth.models import Group

from .models import Contest, MediaItem, Nominee


@admin.action(description="Approve selected")
def approve(modeladmin, request, queryset):
    queryset.update(status=MediaItem.APPROVED)


@admin.action(description="Reject selected")
def reject(modeladmin, request, queryset):
    queryset.update(status=MediaItem.REJECTED)


@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ["preview", "title", "artist", "culture", "kind", "license", "status", "created_at"]
    list_filter = ["status", "kind", "culture__branch", "is_own_work"]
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
    list_display = ["title", "nominations_open", "voting_open", "show_counts"]
    list_editable = ["nominations_open", "voting_open", "show_counts"]
    list_display_links = ["title"]

    def has_add_permission(self, request):
        return not Contest.objects.exists()


@admin.action(description="Approve selected nominees")
def approve_nominees(modeladmin, request, queryset):
    queryset.update(status=Nominee.APPROVED)


@admin.action(description="Reject selected nominees")
def reject_nominees(modeladmin, request, queryset):
    queryset.update(status=Nominee.REJECTED)


@admin.register(Nominee)
class NomineeAdmin(admin.ModelAdmin):
    list_display = ["preview", "name", "outfit", "culture", "consent", "status", "votes_count", "created_at"]
    list_filter = ["status", "consent"]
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
