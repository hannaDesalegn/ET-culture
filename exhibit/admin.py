from django.contrib import admin
from django.utils.html import format_html

from .models import Branch, Culture, CulturePhoto, LanguageFamily, MediaItem, QuizQuestion, Theme


@admin.register(LanguageFamily)
class LanguageFamilyAdmin(admin.ModelAdmin):
    list_display = ["name", "order"]


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ["name", "family", "order"]
    list_filter = ["family"]


class CulturePhotoInline(admin.TabularInline):
    model = CulturePhoto
    extra = 0


@admin.register(Culture)
class CultureAdmin(admin.ModelAdmin):
    inlines = [CulturePhotoInline]
    list_display = ["name", "self_name", "amharic_name", "branch", "featured", "needs_review"]
    list_filter = ["branch", "featured", "needs_review"]
    list_editable = ["featured", "needs_review"]
    search_fields = ["name", "self_name", "amharic_name", "language"]
    fieldsets = [
        ("Identity", {"fields": ["name", "self_name", "amharic_name", "language", "branch"]}),
        ("Featured", {"fields": ["featured", "order", "hook", "recognition"]}),
        ("Content", {"fields": ["summary", "traditions", "festivals", "food", "clothing", "music", "narration", "source_links"]}),
        ("Accuracy (admin only)", {"fields": ["sources", "needs_review", "review_note"]}),
    ]


@admin.register(Theme)
class ThemeAdmin(admin.ModelAdmin):
    list_display = ["name"]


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


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ["question", "answer", "order"]
