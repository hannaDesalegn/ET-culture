import random

from django.db.models import Count, Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SubmissionForm
from . import quiz_data
from .models import Branch, Culture, CulturePhoto, LanguageFamily, MediaItem, Theme


def approved_media():
    return MediaItem.objects.filter(status=MediaItem.APPROVED)


def featured_cultures():
    return Culture.objects.filter(featured=True).order_by("order").prefetch_related("photos")


def home(request):
    cultures = Culture.objects.order_by("name")
    families = LanguageFamily.objects.prefetch_related(
        Prefetch("branches", queryset=Branch.objects.prefetch_related(Prefetch("cultures", queryset=cultures)))
    )
    families = list(families)
    for family in families:
        branches = list(family.branches.all())
        family.groups = [b for b in branches if len(b.cultures.all()) > 1]
        family.singles = [c for b in branches if len(b.cultures.all()) == 1 for c in b.cultures.all()]
    featured = list(featured_cultures())
    # The hero uses a photo that is not any featured card's cover, so nothing repeats on the page
    covers = {c.cover.pk for c in featured if c.cover}
    hero = CulturePhoto.objects.exclude(pk__in=covers).filter(commons_file__startswith="Spice Market").first()
    return render(request, "exhibit/home.html", {
        "families": families,
        "unclassified_count": Culture.objects.filter(branch__isnull=True).count(),
        "culture_count": Culture.objects.count(),
        "featured": featured,
        "hero": hero,
        "recent": approved_media().filter(image__gt="")[:6],
        "quiz_count": len(quiz_data.QUESTIONS) + len(quiz_data.FLAG_REGIONS),
    })


SECTIONS = [
    ("traditions", "Ways of life"),
    ("festivals", "Festivals and gatherings"),
    ("music", "Music and dance"),
    ("food", "Food and coffee"),
    ("farming", "Farming and herding"),
    ("clothing", "Clothing and crafts"),
]


def culture_detail(request, slug):
    culture = get_object_or_404(Culture.objects.select_related("branch__family"), slug=slug)
    photos = list(culture.photos.all())
    cover = culture.cover
    by_section = {p.section: p for p in photos if p.section}
    sections = [
        {"title": title, "body": getattr(culture, field), "photo": by_section.get(field)}
        for field, title in SECTIONS if getattr(culture, field)
    ]
    places = [
        {"title": s["title"], "body": s["body"], "photo": by_section.get(s["title"])}
        for s in culture.extra_sections
    ]
    context = {
        "culture": culture,
        "cover": cover,
        "sections": sections,
        "places": places,
        "more_photos": [p for p in photos if not p.section and p != cover],
        "media": approved_media().filter(culture=culture),
        "related": culture.branch.cultures.exclude(pk=culture.pk) if culture.branch else [],
    }
    if culture.featured:
        featured = list(featured_cultures())
        i = next(n for n, c in enumerate(featured) if c.pk == culture.pk)
        context["prev"] = featured[i - 1]
        context["next"] = featured[(i + 1) % len(featured)]
    return render(request, "exhibit/culture.html", context)


def gallery(request):
    return render(request, "exhibit/gallery.html", {
        "photos": CulturePhoto.objects.select_related("culture").order_by("culture__order", "order"),
        "items": approved_media().select_related("culture"),
    })


def flag_url(file, width=480):
    from urllib.parse import quote
    return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(file)}?width={width}"


def quiz(request):
    urls = {c.name: c.get_absolute_url() for c in Culture.objects.filter(featured=True)}
    bank = []
    for i, q in enumerate(quiz_data.QUESTIONS):
        bank.append({
            "id": f"q{i}", "question": q["q"], "options": q["options"], "answer": q["answer"],
            "explanation": q["why"], "url": urls.get(q.get("culture"), ""),
        })
    regions = [name for _, name in quiz_data.FLAG_REGIONS]
    for i, (file, name) in enumerate(quiz_data.FLAG_REGIONS):
        others = random.sample([r for r in regions if r != name], 3)
        bank.append({
            "id": f"f{i}", "question": "Whose flag is this?", "options": others + [name], "answer": name,
            "explanation": f"This is the flag of {name}.", "url": "", "image": flag_url(file),
        })
    return render(request, "exhibit/quiz.html", {"bank": bank})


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
    slides = []
    for p in CulturePhoto.objects.filter(show_in_slideshow=True).select_related("culture"):
        slides.append({"kind": "image", "image": p.large, "audio": "", "video": "",
                       "title": p.caption, "credit": p.credit, "culture": p.culture.display_name})
    for i in approved_media().filter(show_in_slideshow=True).select_related("culture"):
        slides.append({
            "kind": i.kind,
            "image": i.image.url if i.image else "",
            "audio": i.audio.url if i.audio else "",
            "video": i.video.url if i.video else "",
            "title": i.title, "credit": i.credit,
            "culture": i.culture.display_name if i.culture else "",
        })
    random.shuffle(slides)
    return render(request, "exhibit/slideshow.html", {"slides": slides})
