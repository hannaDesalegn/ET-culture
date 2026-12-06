from django.core.management.base import BaseCommand

from exhibit import featured_data, seed_data
from exhibit.models import Branch, Culture, CulturePhoto, LanguageFamily, Theme

CONTENT_FIELDS = ["traditions", "festivals", "food", "clothing", "music", "farming"]


class Command(BaseCommand):
    help = "Load language families, branches, the census list, featured content and photos. Safe to run twice."

    def handle(self, *args, **options):
        families = {}
        for name, order in seed_data.FAMILIES:
            families[name], _ = LanguageFamily.objects.update_or_create(name=name, defaults={"order": order})

        branches = {}
        for name, family, order, intro in seed_data.BRANCHES:
            branches[name], _ = Branch.objects.update_or_create(
                name=name, defaults={"family": families[family], "order": order, "intro": intro}
            )

        created = 0
        for name, self_name, amharic, language, branch, note in seed_data.CULTURES:
            _, was_created = Culture.objects.get_or_create(
                name=name,
                defaults={
                    "self_name": self_name, "amharic_name": amharic, "language": language,
                    "branch": branches.get(branch) if branch else None,
                    "sources": seed_data.SOURCE_NOTE, "review_note": note, "needs_review": True,
                },
            )
            created += was_created

        for i, item in enumerate(featured_data.FEATURED):
            more = featured_data.MORE.get(item["name"], {})
            culture = Culture.objects.get(name=item["name"])
            culture.featured = True
            culture.order = i
            culture.hook = item["hook"]
            culture.recognition = item["recognition"]
            culture.summary = item["summary"]
            for field in CONTENT_FIELDS:
                setattr(culture, field, more.get(field) or item.get(field, ""))
            culture.extra_sections = item.get("extra", []) or more.get("extra", [])
            culture.places_title = item.get("places_title", "")
            culture.places_intro = item.get("places_intro", "")
            sources = item["sources"] + more.get("sources", [])
            culture.source_links = "\n".join(f"{t} | {u}" for t, u in sources)
            culture.save()
            culture.photos.all().delete()
            photos = list(item["photos"]) + more.get("photos", [])
            for n, photo in enumerate(photos):
                file, caption, author, lic = photo[:4]
                section = photo[4] if len(photo) > 4 else ""
                page = photo[5] if len(photo) > 5 else ""
                external = file.startswith("http")
                CulturePhoto.objects.create(
                    culture=culture, commons_file="" if external else file, image_url=file if external else "",
                    source_page=page, caption=caption, author=author, license=lic, order=n, section=section,
                )

        for name, intro in seed_data.THEMES:
            Theme.objects.get_or_create(name=name, defaults={"intro": intro})

        self.stdout.write(self.style.SUCCESS(
            f"{len(families)} families, {len(branches)} branches, "
            f"{Culture.objects.count()} cultures ({created} new), "
            f"{Culture.objects.filter(featured=True).count()} featured, {CulturePhoto.objects.count()} photos"
        ))
