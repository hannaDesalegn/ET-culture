from django.db import models
from django.utils.text import slugify


class LanguageFamily(models.Model):
    """Top level: Afroasiatic, Nilo-Saharan."""

    name = models.CharField(max_length=100, unique=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "language families"

    def __str__(self):
        return self.name


class Branch(models.Model):
    """Second level: Semitic, Cushitic, Omotic, Surmic, Nilotic..."""

    family = models.ForeignKey(LanguageFamily, on_delete=models.PROTECT, related_name="branches")
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    intro = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["family__order", "order", "name"]
        verbose_name_plural = "branches"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.family})"

    @property
    def short_intro(self):
        return self.intro.split(". ")[0].rstrip(".") + "." if self.intro else ""


class Culture(models.Model):
    """One people / nationality. The main unit of the exhibition."""

    name = models.CharField(max_length=120, unique=True, help_text="Name used in the official list")
    slug = models.SlugField(unique=True, blank=True)
    self_name = models.CharField(max_length=120, blank=True, help_text="Name the people use for themselves")
    amharic_name = models.CharField(max_length=120, blank=True)
    language = models.CharField(max_length=120, blank=True)
    branch = models.ForeignKey(
        Branch, on_delete=models.SET_NULL, null=True, blank=True, related_name="cultures",
        help_text="Leave empty if not yet classified; it then shows under 'Other recognized peoples'",
    )

    featured = models.BooleanField(default=False, help_text="Has full content (story, narration, media)")
    order = models.PositiveIntegerField(default=100, help_text="Order among featured cultures")
    hook = models.CharField(max_length=160, blank=True, help_text="One line shown on the featured card")
    recognition = models.CharField(max_length=160, blank=True, help_text="e.g. UNESCO World Heritage, 2011")
    summary = models.TextField(blank=True)
    traditions = models.TextField(blank=True, help_text="Customs, ceremonies, ways of life")
    festivals = models.TextField(blank=True)
    food = models.TextField(blank=True)
    clothing = models.TextField(blank=True)
    music = models.TextField(blank=True, help_text="Music, dance, instruments")
    farming = models.TextField(blank=True, help_text="Farming, herding, fishing")
    places_title = models.CharField(max_length=120, blank=True)
    places_intro = models.TextField(blank=True)
    extra_sections = models.JSONField(default=list, blank=True, help_text='[{"title": "...", "body": "..."}]')
    narration = models.FileField(upload_to="narrations/", blank=True)

    source_links = models.TextField(blank=True, help_text="Public sources, one per line: Title | URL")

    # Accuracy tracking, admin only, never shown to visitors
    sources = models.TextField(blank=True, help_text="Where the information comes from")
    needs_review = models.BooleanField(default=True, help_text="Uncheck once names and classification are verified")
    review_note = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def display_name(self):
        return self.self_name or self.name

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse("exhibit:culture", args=[self.slug])

    @property
    def source_list(self):
        out = []
        for line in self.source_links.splitlines():
            if "|" in line:
                title, url = line.split("|", 1)
                out.append((title.strip(), url.strip()))
        return out

    @property
    def cover(self):
        photos = list(self.photos.all())
        return next((p for p in photos if not p.section), photos[0] if photos else None)


class CulturePhoto(models.Model):
    """A freely licensed photograph hosted on Wikimedia Commons."""

    culture = models.ForeignKey(Culture, on_delete=models.CASCADE, related_name="photos")
    commons_file = models.CharField(max_length=255, blank=True, help_text="File name on Wikimedia Commons, without 'File:'")
    image_url = models.URLField(max_length=500, blank=True, help_text="Direct image URL when the photo is not on Commons")
    source_page = models.URLField(max_length=500, blank=True, help_text="Page of the photo on its source site")
    caption = models.CharField(max_length=255, blank=True)
    author = models.CharField(max_length=150)
    license = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)
    section = models.CharField(max_length=60, blank=True,
                               help_text="Show beside this section: traditions, festivals, music, food, farming, clothing, or a place title")
    show_in_slideshow = models.BooleanField(default=True)

    class Meta:
        ordering = ["culture", "order"]

    def __str__(self):
        return self.commons_file or self.image_url

    def url(self, width=1400):
        from urllib.parse import quote
        if self.image_url:
            return self.image_url
        return f"https://commons.wikimedia.org/wiki/Special:FilePath/{quote(self.commons_file)}?width={width}"

    @property
    def large(self):
        return self.url(1600)

    @property
    def thumb(self):
        return self.url(800)

    @property
    def page_url(self):
        from urllib.parse import quote
        if self.source_page:
            return self.source_page
        return "https://commons.wikimedia.org/wiki/File:" + quote(self.commons_file.replace(" ", "_"))

    @property
    def credit(self):
        where = "Flickr" if "flickr.com" in self.source_page else "Wikimedia Commons"
        return f"{self.author}, {self.license}, via {where}"


class Theme(models.Model):
    """Things shared across cultures: coffee ceremony, New Year, weddings..."""

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    intro = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class MediaItem(models.Model):
    IMAGE, AUDIO, VIDEO = "image", "audio", "video"
    KINDS = [(IMAGE, "Image / artwork"), (AUDIO, "Audio"), (VIDEO, "Video")]

    PENDING, APPROVED, REJECTED = "pending", "approved", "rejected"
    STATUSES = [(PENDING, "Pending"), (APPROVED, "Approved"), (REJECTED, "Rejected")]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    kind = models.CharField(max_length=10, choices=KINDS, default=IMAGE)
    image = models.ImageField(upload_to="art/", blank=True)
    audio = models.FileField(upload_to="audio/", blank=True, help_text="Optional sound that goes with the image")
    video = models.FileField(upload_to="video/", blank=True)

    culture = models.ForeignKey(Culture, on_delete=models.SET_NULL, null=True, blank=True, related_name="media")
    themes = models.ManyToManyField(Theme, blank=True, related_name="media")

    # Who made it and whether we may show it
    artist = models.CharField(max_length=150, help_text="Creator's name as it should appear")
    contact = models.CharField(max_length=150, blank=True, help_text="Phone or email, never shown publicly")
    source_url = models.URLField(blank=True, help_text="For public media: where it was taken from")
    license = models.CharField(max_length=100, blank=True, help_text="e.g. Own work, CC BY 4.0, Pexels License")
    is_own_work = models.BooleanField(default=False)

    status = models.CharField(max_length=10, choices=STATUSES, default=PENDING)
    show_in_slideshow = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} by {self.artist}"

    @property
    def credit(self):
        parts = [self.artist]
        if self.license:
            parts.append(self.license)
        return ", ".join(parts)


class Contest(models.Model):
    """One row the coordinators edit in the admin to run the best-outfit vote."""

    title = models.CharField(max_length=120, default="Best Cultural Outfit")
    intro = models.TextField(blank=True, default="Celebrating the attendee whose outfit best honours an Ethiopian culture. Tap the heart on your favourite.")
    nominations_open = models.BooleanField(default=True, help_text="People can send nominations")
    voting_open = models.BooleanField(default=False, help_text="People can tap hearts. Turn on when the contest starts, off when it ends")
    show_counts = models.BooleanField(default=True, help_text="Show live vote counts to everyone")

    class Meta:
        verbose_name = "Outfit contest settings"
        verbose_name_plural = "Outfit contest settings"

    def __str__(self):
        return self.title

    @classmethod
    def current(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Nominee(models.Model):
    PENDING, APPROVED, REJECTED = "pending", "approved", "rejected"
    STATUSES = [(PENDING, "Pending"), (APPROVED, "Approved"), (REJECTED, "Rejected")]

    name = models.CharField(max_length=120, help_text="Name or social username, as it should appear")
    photo = models.ImageField(upload_to="nominees/")
    outfit = models.CharField(max_length=200, blank=True, help_text="What they are wearing, for example Gurage dress")
    culture = models.ForeignKey(Culture, on_delete=models.SET_NULL, null=True, blank=True, related_name="nominees")
    nominated_by = models.CharField(max_length=120, blank=True)
    contact = models.CharField(max_length=150, blank=True, help_text="Never shown publicly")
    consent = models.BooleanField(default=False, help_text="The nominee agreed to be photographed and shown")
    status = models.CharField(max_length=10, choices=STATUSES, default=PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return self.name


class Vote(models.Model):
    """One vote per phone. The token lives in a cookie; voting again moves the vote."""

    nominee = models.ForeignKey(Nominee, on_delete=models.CASCADE, related_name="votes")
    voter = models.CharField(max_length=64, unique=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.voter[:8]} for {self.nominee}"
