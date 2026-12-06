from django.core.management.base import BaseCommand

from exhibit import featured_data, seed_data
from exhibit.models import Branch, Culture, CulturePhoto, LanguageFamily, QuizQuestion, Theme


class Command(BaseCommand):
    help = "Load language families, branches, the census list of peoples and themes. Safe to run twice."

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
                    "self_name": self_name,
                    "amharic_name": amharic,
                    "language": language,
                    "branch": branches.get(branch) if branch else None,
                    "sources": seed_data.SOURCE_NOTE,
                    "review_note": note,
                    "needs_review": True,
                },
            )
            created += was_created

        for i, item in enumerate(featured_data.FEATURED):
            culture = Culture.objects.get(name=item["name"])
            culture.featured = True
            culture.order = i
            culture.hook = item["hook"]
            culture.recognition = item["recognition"]
            culture.summary = item["summary"]
            culture.traditions = item.get("traditions", "")
            culture.festivals = item.get("festivals", "")
            culture.source_links = "\n".join(f"{t} | {u}" for t, u in item["sources"])
            culture.save()
            culture.photos.all().delete()
            for n, (file, caption, author, lic) in enumerate(item["photos"]):
                CulturePhoto.objects.create(culture=culture, commons_file=file, caption=caption,
                                            author=author, license=lic, order=n)
            question, explanation = item["quiz"]
            QuizQuestion.objects.update_or_create(
                answer=culture, defaults={"question": question, "explanation": explanation, "order": i}
            )

        for name, intro in seed_data.THEMES:
            Theme.objects.get_or_create(name=name, defaults={"intro": intro})

        self.stdout.write(self.style.SUCCESS(
            f"{len(families)} families, {len(branches)} branches, "
            f"{Culture.objects.count()} cultures ({created} new), "
            f"{Culture.objects.filter(featured=True).count()} featured, {CulturePhoto.objects.count()} photos"
        ))
