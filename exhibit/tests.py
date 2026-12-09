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
        self.assertIn("Explore the cultures", html)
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

    def test_featured_cultures_have_story_and_sources(self):
        featured = Culture.objects.filter(featured=True)
        self.assertEqual(featured.count(), 13)
        for c in featured:
            self.assertTrue(c.summary, c.name)
            self.assertTrue(c.traditions or c.festivals or c.farming or c.music, c.name)
            self.assertTrue(c.source_list, c.name)

    def test_amhara_page_has_places_and_sections(self):
        amhara = Culture.objects.get(name="Amhara")
        html = self.client.get(amhara.get_absolute_url()).content.decode()
        for text in ["Gondar, Gojjam and Wollo", "not separate peoples", "Music and dance", "Food and coffee", "Clothing and crafts"]:
            self.assertIn(text, html)
        # each place and several sections carry their own photo
        self.assertIn("Tis Abay, the Blue Nile Falls", html)
        self.assertIn("Bete Giyorgis", html)
        self.assertIn("with-photo", html)

    def test_tigray_has_places_with_photos(self):
        html = self.client.get(Culture.objects.get(name="Tigrayans").get_absolute_url()).content.decode()
        for text in ["Aksum", "Debre Damo", "Gheralta", "Negash", "Stele 2 at Aksum", "Eating tihlo"]:
            self.assertIn(text, html)

    def test_tigray_places_use_two_by_two_grid(self):
        html = self.client.get(Culture.objects.get(name="Tigrayans").get_absolute_url()).content.decode()
        self.assertIn('places-grid n4', html)

    def test_sources_collapse_after_three(self):
        html = self.client.get(Culture.objects.get(name="Tigrayans").get_absolute_url()).content.decode()
        self.assertIn('id="sources-toggle"', html)
        self.assertIn('aria-expanded="false"', html)
        self.assertIn('class="more-source" hidden', html)

    def test_amhara_clothing_shows_real_kemis_not_wedding_gown(self):
        html = self.client.get(Culture.objects.get(name="Amhara").get_absolute_url()).content.decode()
        self.assertNotIn("8756229693", html)
        self.assertIn("Habesha_Dress.jpg", html)

    def test_deeper_sections_render_with_photos(self):
        checks = {
            "Harari": ["Shuwalid", "The hyena men", "28398246962"],
            "Afar": ["Lake Asale", "Berahile", "amole"],
            "Konso": ["cheka", "Food and coffee", "Farming and herding"],
            "Oromo": ["Hora Arsadi", "Siinqee"],
            "Gurage": ["round house", "Traditional_gurage_house.jpg"],
            "Hamar": ["Evangadi"],
        }
        for name, texts in checks.items():
            html = self.client.get(Culture.objects.get(name=name).get_absolute_url()).content.decode()
            for t in texts:
                self.assertIn(t, html, f"{name}: {t}")

    def test_cover_photo_not_repeated_in_sections(self):
        amhara = Culture.objects.get(name="Amhara")
        self.assertEqual(amhara.cover.section, "")
        html = self.client.get(amhara.get_absolute_url()).content.decode()
        self.assertEqual(html.count("<figcaption>Fasil Ghebbi, the royal compound in Gondar."), 1)

    def test_culture_without_photo_renders(self):
        nuer = Culture.objects.get(name="Nuer")
        self.assertTrue(nuer.photos.exists())
        html = self.client.get(nuer.get_absolute_url()).content.decode()
        self.assertIn("via Flickr", html)
        self.assertIn("live.staticflickr.com", html)

    def test_featured_page_shows_story_credit_and_pager(self):
        konso = Culture.objects.get(name="Konso")
        html = self.client.get(reverse("exhibit:culture", args=[konso.slug])).content.decode()
        self.assertIn("dry-stone terraces", html)
        self.assertIn("via Wikimedia Commons", html)
        self.assertIn("whc.unesco.org/en/list/1333", html)
        self.assertNotIn("Previous", html)
        self.assertIn("Other Cushitic peoples", html)

    def test_home_has_people_search_and_tab_bar(self):
        html = self.client.get(reverse("exhibit:home")).content.decode()
        self.assertIn('id="people-q"', html)
        self.assertIn('class="tabbar"', html)
        self.assertIn('data-names="Gurage', html)
        self.assertEqual(html.count('<details class="branch-col"'), 4)

    def test_quiz_links_hidden_by_default(self):
        quiz_url = reverse("exhibit:quiz")
        for url in [reverse("exhibit:home"), Culture.objects.get(name="Konso").get_absolute_url()]:
            html = self.client.get(url).content.decode()
            self.assertNotIn(f'href="{quiz_url}"', html, url)

    def test_quiz_links_shown_when_enabled(self):
        with self.settings(SHOW_QUIZ=True):
            html = self.client.get(reverse("exhibit:home")).content.decode()
        self.assertIn(f'href="{reverse("exhibit:quiz")}"', html)

    def test_quiz_bank_is_valid_and_has_flags(self):
        import json, re
        html = self.client.get(reverse("exhibit:quiz")).content.decode()
        bank = json.loads(re.search(r'id="quiz-bank" type="application/json">(.*?)</script>', html, re.S).group(1))
        self.assertGreaterEqual(len(bank), 45)
        self.assertEqual(len({q["id"] for q in bank}), len(bank))
        for q in bank:
            self.assertIn(q["answer"], q["options"])
            self.assertEqual(len(set(q["options"])), 4)
        self.assertTrue(any(q.get("image") for q in bank))


def phone_photo():
    """A big JPEG with a GPS tag in its EXIF, like a phone photo."""
    img = Image.new("RGB", (3000, 4000), (120, 90, 60))
    exif = Image.Exif()
    exif[0x8825] = {2: (9.0, 1.0, 0.0)}  # GPSInfo
    buf = io.BytesIO()
    img.save(buf, "JPEG", exif=exif)
    return SimpleUploadedFile("IMG_1234.jpg", buf.getvalue(), content_type="image/jpeg")


@override_settings(MEDIA_ROOT=TMP_MEDIA)
class OutfitVoteTests(TestCase):
    def setUp(self):
        from .models import Contest, Nominee
        self.contest = Contest.current()
        self.a = Nominee.objects.create(name="Selam", photo=png("a.png"), consent=True, status=Nominee.APPROVED)
        self.b = Nominee.objects.create(name="Abel", photo=png("b.png"), consent=True, status=Nominee.APPROVED)

    def open_voting(self):
        self.contest.voting_open = True
        self.contest.save()

    def test_nomination_is_pending_resized_and_stripped(self):
        from .models import Nominee
        r = self.client.post(reverse("exhibit:nominate"), {
            "name": "Hirut", "photo": phone_photo(), "outfit": "Habesha kemis", "consent": "on",
        })
        self.assertContains(r, "Thank you")
        n = Nominee.objects.get(name="Hirut")
        self.assertEqual(n.status, Nominee.PENDING)
        with Image.open(n.photo.path) as img:
            self.assertLessEqual(max(img.size), 1600)
            self.assertNotIn(0x8825, img.getexif())
        self.assertNotContains(self.client.get(reverse("exhibit:vote")), "Hirut")

    def test_nomination_needs_consent(self):
        r = self.client.post(reverse("exhibit:nominate"), {"name": "X", "photo": phone_photo()})
        self.assertEqual(r.status_code, 200)
        self.assertNotContains(r, "Thank you")

    def test_vote_closed_by_default(self):
        from .models import Vote
        self.client.post(reverse("exhibit:cast_vote", args=[self.a.pk]))
        self.assertEqual(Vote.objects.count(), 0)

    def test_one_vote_per_phone_and_it_can_move(self):
        from .models import Vote
        self.open_voting()
        self.client.post(reverse("exhibit:cast_vote", args=[self.a.pk]))
        self.client.post(reverse("exhibit:cast_vote", args=[self.b.pk]))
        self.assertEqual(Vote.objects.count(), 1)
        self.assertEqual(Vote.objects.get().nominee, self.b)
        html = self.client.get(reverse("exhibit:vote")).content.decode()
        self.assertIn(f'id="n{self.b.pk}"', html)
        self.assertIn('aria-pressed="true" aria-label="Give your heart to Abel"', html)
        # a second phone adds a second vote
        other = self.client_class()
        other.post(reverse("exhibit:cast_vote", args=[self.b.pk]))
        self.assertEqual(Vote.objects.filter(nominee=self.b).count(), 2)

    def test_heart_answers_with_json_counts(self):
        self.open_voting()
        r = self.client.post(reverse("exhibit:cast_vote", args=[self.a.pk]), HTTP_X_REQUESTED_WITH="fetch")
        data = r.json()
        self.assertTrue(data["ok"])
        self.assertEqual(data["mine"], self.a.pk)
        self.assertEqual(data["counts"][str(self.a.pk)], 1)
        self.contest.voting_open = False
        self.contest.save()
        r = self.client.post(reverse("exhibit:cast_vote", args=[self.b.pk]), HTTP_X_REQUESTED_WITH="fetch")
        self.assertEqual(r.json(), {"ok": False, "reason": "closed"})

    def test_cannot_vote_for_pending_nominee(self):
        from .models import Nominee, Vote
        self.open_voting()
        self.a.status = Nominee.PENDING
        self.a.save()
        r = self.client.post(reverse("exhibit:cast_vote", args=[self.a.pk]))
        self.assertEqual(r.status_code, 404)
        self.assertEqual(Vote.objects.count(), 0)

    def test_board_hides_counts_when_turned_off(self):
        self.contest.show_counts = False
        self.contest.save()
        html = self.client.get(reverse("exhibit:vote_board")).content.decode()
        self.assertIn("Selam", html)
        self.assertNotIn('class="count"', html)


class CoordinatorAdminTests(TestCase):
    def setUp(self):
        from django.contrib.auth.models import User
        self.owner = User.objects.create_superuser("owner", "o@example.com", "pw-owner-123")
        self.client.force_login(self.owner)

    def add_coordinator(self, name="hiwot"):
        return self.client.post("/admin/auth/user/add/", {
            "username": name, "password1": "Strong-pass-4821", "password2": "Strong-pass-4821",
            "coordinator": "on", "usable_password": "true",
        })

    def test_add_user_form_is_simple(self):
        html = self.client.get("/admin/auth/user/add/").content.decode()
        self.assertIn('name="coordinator"', html)
        self.assertNotIn("user_permissions", html)
        self.assertNotIn('name="groups"', html)

    def test_coordinator_can_run_contest_but_not_users(self):
        from django.contrib.auth.models import User
        from .models import Contest
        self.add_coordinator()
        hiwot = User.objects.get(username="hiwot")
        self.assertTrue(hiwot.is_staff)
        self.assertFalse(hiwot.is_superuser)
        c = self.client_class()
        c.force_login(hiwot)
        self.assertEqual(c.get("/admin/").status_code, 200)
        self.assertEqual(c.get("/admin/exhibit/nominee/").status_code, 200)
        self.assertEqual(c.get("/admin/auth/user/").status_code, 403)
        contest = Contest.current()
        r = c.post(f"/admin/exhibit/contest/{contest.pk}/change/", {  # redirects back to the form
            "title": contest.title, "intro": contest.intro,
            "nominations_open": "on", "voting_open": "on", "show_counts": "on",
        })
        self.assertEqual(r.status_code, 302)
        self.assertTrue(Contest.current().voting_open)

    def test_unticking_removes_access(self):
        from django.contrib.auth.models import User
        self.add_coordinator()
        hiwot = User.objects.get(username="hiwot")
        self.client.post(f"/admin/auth/user/{hiwot.pk}/change/", {"username": "hiwot", "is_active": "on"})
        hiwot.refresh_from_db()
        self.assertFalse(hiwot.is_staff)
        self.assertFalse(hiwot.groups.exists())


@override_settings(MEDIA_ROOT=TMP_MEDIA)
class AdminRowLinksTests(TestCase):
    def test_nominee_rows_have_edit_and_delete(self):
        from django.contrib.auth.models import User
        from .models import Nominee
        self.client.force_login(User.objects.create_superuser("o", "o@example.com", "pw-123-abc"))
        n = Nominee.objects.create(name="@selam.t", photo=png("a.png"), consent=True)
        html = self.client.get("/admin/exhibit/nominee/").content.decode()
        self.assertIn(f'href="/admin/exhibit/nominee/{n.pk}/change/">Edit</a>', html)
        self.assertIn(f'href="/admin/exhibit/nominee/{n.pk}/delete/"', html)
        self.assertIn(">@selam.t</a>", html)
        r = self.client.post(f"/admin/exhibit/nominee/{n.pk}/delete/", {"post": "yes"})
        self.assertEqual(r.status_code, 302)
        self.assertFalse(Nominee.objects.exists())
