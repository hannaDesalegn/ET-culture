import random
import secrets
from datetime import timedelta

from django.db.models import Count, Prefetch, Q
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import NominationForm, SubmissionForm
from . import quiz_data
from .models import Branch, Contest, Culture, CulturePhoto, LanguageFamily, MediaItem, Nominee, Theme, Vote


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


# Best-outfit vote ---------------------------------------------------------

VOTER_COOKIE = "voter"
VOTES_PER_IP_PER_10_MIN = 150  # loose: a whole campus can share one IP


def client_ip(request):
    fwd = request.META.get("HTTP_X_FORWARDED_FOR", "")
    return (fwd.split(",")[0].strip() or request.META.get("REMOTE_ADDR")) or None


def voter_token(request):
    return request.get_signed_cookie(VOTER_COOKIE, default=None, salt="vote")


def approved_nominees():
    return (Nominee.objects.filter(status=Nominee.APPROVED)
            .select_related("culture").annotate(vote_count=Count("votes")))


def vote(request):
    contest = Contest.current()
    token = voter_token(request)
    mine = Vote.objects.filter(voter=token).values_list("nominee_id", flat=True).first() if token else None
    nominees = list(approved_nominees())
    total = sum(n.vote_count for n in nominees)
    return render(request, "exhibit/vote.html", {
        "contest": contest, "nominees": nominees, "mine": mine, "total": total,
        "flash": request.GET.get("done"),
    })


def vote_counts(contest):
    if not contest.show_counts:
        return {}
    return {str(n.pk): n.vote_count for n in approved_nominees()}


@require_POST
def cast_vote(request, pk):
    contest = Contest.current()
    wants_json = request.headers.get("X-Requested-With") == "fetch"

    def refuse(reason):
        if wants_json:
            return JsonResponse({"ok": False, "reason": reason}, status=409)
        return redirect(f"/vote/?done={reason}")

    if not contest.voting_open:
        return refuse("closed")
    nominee = get_object_or_404(Nominee, pk=pk, status=Nominee.APPROVED)
    ip = client_ip(request)
    token = voter_token(request)
    is_new = not (token and Vote.objects.filter(voter=token).exists())
    if is_new and ip:
        since = timezone.now() - timedelta(minutes=10)
        if Vote.objects.filter(ip=ip, created_at__gte=since).count() >= VOTES_PER_IP_PER_10_MIN:
            return refuse("busy")
    token = token or secrets.token_hex(16)
    Vote.objects.update_or_create(voter=token, defaults={"nominee": nominee, "ip": ip})
    if wants_json:
        response = JsonResponse({"ok": True, "mine": nominee.pk, "name": nominee.name,
                                 "counts": vote_counts(contest)})
    else:
        response = redirect(f"/vote/?done=ok#n{nominee.pk}")
    response.set_signed_cookie(VOTER_COOKIE, token, salt="vote", max_age=60 * 60 * 24 * 30,
                               httponly=True, samesite="Lax", secure=not settings.DEBUG)
    return response


def nominate(request):
    contest = Contest.current()
    form = NominationForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and contest.nominations_open and form.is_valid():
        form.save()
        return render(request, "exhibit/nominate.html", {"contest": contest, "done": True})
    return render(request, "exhibit/nominate.html", {"contest": contest, "form": form})


def vote_board(request):
    contest = Contest.current()
    nominees = sorted(approved_nominees(), key=lambda n: -n.vote_count)
    show = contest.show_counts or request.user.is_staff
    return render(request, "exhibit/vote_board.html", {
        "contest": contest, "nominees": nominees, "show": show,
        "total": sum(n.vote_count for n in nominees),
    })
