from django.db.models import Count, Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SubmissionForm
from .models import Branch, Culture, LanguageFamily, MediaItem, Theme


def approved_media():
    return MediaItem.objects.filter(status=MediaItem.APPROVED)


def home(request):
    approved = Count("media", filter=Q(media__status=MediaItem.APPROVED))
    cultures_qs = Culture.objects.annotate(media_count=approved).order_by("name")
    families = LanguageFamily.objects.prefetch_related(
        Prefetch("branches", queryset=Branch.objects.prefetch_related(
            Prefetch("cultures", queryset=cultures_qs)
        ))
    )
    return render(request, "exhibit/home.html", {
        "families": families,
        "unclassified": cultures_qs.filter(branch__isnull=True),
        "all_cultures": cultures_qs,
        "culture_count": Culture.objects.count(),
        "featured": Culture.objects.filter(featured=True),
        "recent": approved_media().filter(image__gt="")[:8],
    })


def culture_detail(request, slug):
    culture = get_object_or_404(Culture.objects.select_related("branch__family"), slug=slug)
    related = []
    if culture.branch:
        related = culture.branch.cultures.exclude(pk=culture.pk)
    return render(request, "exhibit/culture.html", {
        "culture": culture,
        "media": approved_media().filter(culture=culture),
        "related": related,
    })


def gallery(request):
    items = approved_media().select_related("culture")
    theme = None
    if slug := request.GET.get("theme"):
        theme = get_object_or_404(Theme, slug=slug)
        items = items.filter(themes=theme)
    return render(request, "exhibit/gallery.html", {
        "items": items, "themes": Theme.objects.all(), "active_theme": theme,
    })


def submit(request):
    form = SubmissionForm(request.POST or None, request.FILES or None,
                          initial={"culture": request.GET.get("culture")})
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("exhibit:thanks")
    return render(request, "exhibit/submit.html", {"form": form})


def thanks(request):
    return render(request, "exhibit/thanks.html")


def slideshow(request):
    items = approved_media().filter(show_in_slideshow=True).select_related("culture").order_by("?")
    return render(request, "exhibit/slideshow.html", {"items": items})
