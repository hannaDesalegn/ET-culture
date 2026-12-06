import random

from django.db.models import Count, Prefetch, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SubmissionForm
from .models import Branch, Culture, CulturePhoto, LanguageFamily, MediaItem, QuizQuestion, Theme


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
        "quiz_count": QuizQuestion.objects.count(),
    })


def culture_detail(request, slug):
    culture = get_object_or_404(Culture.objects.select_related("branch__family"), slug=slug)
    photos = list(culture.photos.all())
    context = {
        "culture": culture,
        "cover": photos[0] if photos else None,
        "more_photos": photos[1:],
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


def quiz(request):
    questions = list(QuizQuestion.objects.select_related("answer"))
    names = [q.answer.display_name for q in questions]
    data = []
    for q in questions:
        wrong = random.sample([n for n in names if n != q.answer.display_name], k=min(3, len(names) - 1))
        options = wrong + [q.answer.display_name]
        random.shuffle(options)
        data.append({
            "question": q.question,
            "options": options,
            "answer": q.answer.display_name,
            "explanation": q.explanation,
            "url": q.answer.get_absolute_url(),
        })
    random.shuffle(data)
    return render(request, "exhibit/quiz.html", {"questions": data})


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
