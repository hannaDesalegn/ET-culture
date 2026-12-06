from django.core.management.base import BaseCommand

from exhibit import seed_data
from exhibit.models import Branch, Culture, LanguageFamily, Theme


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

        for name, intro in seed_data.THEMES:
            Theme.objects.get_or_create(name=name, defaults={"intro": intro})

        self.stdout.write(self.style.SUCCESS(
            f"{len(families)} families, {len(branches)} branches, "
            f"{Culture.objects.count()} cultures ({created} new), {Theme.objects.count()} themes"
        ))
