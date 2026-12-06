import io
import shutil
import tempfile

from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Culture, MediaItem

TMP_MEDIA = tempfile.mkdtemp()


def png(name="art.png"):
    buf = io.BytesIO()
    Image.new("RGB", (40, 30), (180, 120, 90)).save(buf, "PNG")
    return SimpleUploadedFile(name, buf.getvalue(), content_type="image/png")


@override_settings(MEDIA_ROOT=TMP_MEDIA)
class ExhibitTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_cultures", verbosity=0)

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TMP_MEDIA, ignore_errors=True)

    def test_seed_is_idempotent(self):
        before = Culture.objects.count()
        call_command("seed_cultures", verbosity=0)
        self.assertEqual(Culture.objects.count(), before)

    def test_pages_load(self):
        oromo = Culture.objects.get(name="Oromo")
        for url in [reverse("exhibit:home"), reverse("exhibit:gallery"), reverse("exhibit:submit"), reverse("exhibit:quiz"),
                    reverse("exhibit:slideshow"), reverse("exhibit:culture", args=[oromo.slug])]:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_home_groups_by_branch(self):
        html = self.client.get(reverse("exhibit:home")).content.decode()
        self.assertIn("Cushitic", html)
        self.assertIn("Oromoo", html)
        self.assertIn("Nine cultures in depth", html)
        self.assertNotIn("Are you from", html)

    def test_submission_is_pending_until_approved(self):
        culture = Culture.objects.get(name="Sidama")
        resp = self.client.post(reverse("exhibit:submit"), {
            "title": "Fichee morning", "artist": "Test Artist", "culture": culture.pk,
            "is_own_work": "on", "confirm_rights": "on", "image": png(),
        })
        self.assertRedirects(resp, reverse("exhibit:thanks"))
        item = MediaItem.objects.get(title="Fichee morning")
        self.assertEqual(item.status, MediaItem.PENDING)
        self.assertEqual(item.license, "Own work")

        gallery = self.client.get(reverse("exhibit:gallery")).content.decode()
        self.assertNotIn("Fichee morning", gallery)

        item.status = MediaItem.APPROVED
        item.save()
        self.assertIn("Fichee morning", self.client.get(reverse("exhibit:gallery")).content.decode())
        self.assertIn("Fichee morning", self.client.get(reverse("exhibit:slideshow")).content.decode())

    def test_submission_needs_a_file(self):
        resp = self.client.post(reverse("exhibit:submit"), {
            "title": "Nothing", "artist": "X", "is_own_work": "on", "confirm_rights": "on",
        })
        self.assertContains(resp, "Add at least one file")

    def test_not_own_work_needs_source(self):
        resp = self.client.post(reverse("exhibit:submit"), {
            "title": "Found photo", "artist": "X", "confirm_rights": "on", "image": png(),
        })
        self.assertContains(resp, "tell us where it comes from")

    def test_rights_confirmation_required(self):
        resp = self.client.post(reverse("exhibit:submit"), {
            "title": "No consent", "artist": "X", "is_own_work": "on", "image": png(),
        })
        self.assertEqual(MediaItem.objects.filter(title="No consent").count(), 0)
        self.assertEqual(resp.status_code, 200)

    def test_contact_never_shown_publicly(self):
        MediaItem.objects.create(title="Shown", artist="A", contact="0911000000",
                                 image=png(), status=MediaItem.APPROVED)
        for url in [reverse("exhibit:gallery"), reverse("exhibit:slideshow"), reverse("exhibit:home")]:
            self.assertNotIn("0911000000", self.client.get(url).content.decode())

    def test_featured_cultures_have_story_photos_sources_and_quiz(self):
        from .models import QuizQuestion
        featured = Culture.objects.filter(featured=True)
        self.assertEqual(featured.count(), 9)
        for c in featured:
            self.assertTrue(c.summary and (c.traditions or c.festivals), c.name)
            self.assertTrue(c.photos.exists(), c.name)
            self.assertTrue(c.source_list, c.name)
            self.assertTrue(QuizQuestion.objects.filter(answer=c).exists(), c.name)

    def test_featured_page_shows_story_credit_and_pager(self):
        konso = Culture.objects.get(name="Konso")
        html = self.client.get(reverse("exhibit:culture", args=[konso.slug])).content.decode()
        self.assertIn("dry-stone terraces", html)
        self.assertIn("via Wikimedia Commons", html)
        self.assertIn("whc.unesco.org/en/list/1333", html)
        self.assertIn("Next", html)

    def test_quiz_options_include_answer(self):
        import json, re
        html = self.client.get(reverse("exhibit:quiz")).content.decode()
        data = json.loads(re.search(r'id="quiz-data" type="application/json">(.*?)</script>', html, re.S).group(1))
        self.assertEqual(len(data), 9)
        for q in data:
            self.assertIn(q["answer"], q["options"])
            self.assertEqual(len(set(q["options"])), 4)
