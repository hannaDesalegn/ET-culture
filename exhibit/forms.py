from django import forms
from django.core.validators import FileExtensionValidator

from .models import Culture, MediaItem, Nominee, Theme

MB = 1024 * 1024
LIMITS = {"image": 10 * MB, "audio": 20 * MB, "video": 30 * MB}

IMAGE_EXT = ["jpg", "jpeg", "png", "webp"]
AUDIO_EXT = ["mp3", "m4a", "ogg", "wav"]
VIDEO_EXT = ["mp4", "webm"]


class SubmissionForm(forms.ModelForm):
    image = forms.ImageField(
        required=False, validators=[FileExtensionValidator(IMAGE_EXT)],
        help_text="JPG, PNG or WEBP, up to 10 MB",
    )
    audio = forms.FileField(
        required=False, validators=[FileExtensionValidator(AUDIO_EXT)],
        help_text="MP3, M4A, OGG or WAV, up to 20 MB",
    )
    video = forms.FileField(
        required=False, validators=[FileExtensionValidator(VIDEO_EXT)],
        help_text="MP4 or WEBM, up to 30 MB",
    )
    culture = forms.ModelChoiceField(
        queryset=Culture.objects.all(), required=False,
        empty_label="Not about one specific culture",
    )
    themes = forms.ModelMultipleChoiceField(
        queryset=Theme.objects.all(), required=False, widget=forms.CheckboxSelectMultiple,
    )
    confirm_rights = forms.BooleanField(
        label="I made this work, or I have the right to share it, and it may be shown at the exhibition and on this site.",
    )

    class Meta:
        model = MediaItem
        fields = ["title", "description", "culture", "themes", "image", "audio", "video",
                  "artist", "contact", "is_own_work", "source_url", "license"]
        labels = {
            "artist": "Your name (as it should appear)",
            "contact": "Phone or email",
            "is_own_work": "This is my own work",
            "source_url": "Source link (only if it is not your own work)",
            "license": "License (only if it is not your own work)",
        }
        help_texts = {"contact": "Only coordinators see this."}
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}

    def clean(self):
        data = super().clean()
        image, audio, video = data.get("image"), data.get("audio"), data.get("video")

        if not (image or audio or video):
            raise forms.ValidationError("Add at least one file: an image, an audio recording or a video.")

        for field, f in (("image", image), ("audio", audio), ("video", video)):
            if f and f.size > LIMITS[field]:
                self.add_error(field, f"This file is too large. The limit is {LIMITS[field] // MB} MB.")

        if not data.get("is_own_work") and not data.get("source_url"):
            self.add_error("source_url", "If the work is not yours, tell us where it comes from.")

        data["kind"] = "video" if video else ("image" if image else "audio")
        return data

    def save(self, commit=True):
        item = super().save(commit=False)
        item.kind = self.cleaned_data["kind"]
        item.status = MediaItem.PENDING
        if item.is_own_work and not item.license:
            item.license = "Own work"
        if commit:
            item.save()
            self.save_m2m()
        return item


def shrink_photo(upload, max_side=1600, quality=82):
    """Resize a phone photo, fix its rotation and drop EXIF (which can hold GPS location)."""
    from io import BytesIO
    from pathlib import Path

    from django.core.files.uploadedfile import InMemoryUploadedFile
    from PIL import Image, ImageOps

    img = Image.open(upload)
    img = ImageOps.exif_transpose(img)
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    img.thumbnail((max_side, max_side))
    buf = BytesIO()
    img.save(buf, "JPEG", quality=quality, optimize=True)
    buf.seek(0)
    name = Path(upload.name).stem[:60] + ".jpg"
    return InMemoryUploadedFile(buf, "photo", name, "image/jpeg", buf.getbuffer().nbytes, None)


class NominationForm(forms.ModelForm):
    photo = forms.ImageField(
        validators=[FileExtensionValidator(IMAGE_EXT)],
        help_text="A clear photo of the full outfit. JPG, PNG or WEBP, up to 15 MB.",
        widget=forms.ClearableFileInput(attrs={"accept": "image/*"}),
    )
    culture = forms.ModelChoiceField(
        queryset=Culture.objects.all(), required=False, label="Culture the outfit comes from",
        empty_label="Not sure, or more than one",
    )
    consent = forms.BooleanField(
        label="The person in the photo agreed to be nominated and to have this photo shown on this site and at the exhibition.",
    )

    class Meta:
        model = Nominee
        fields = ["name", "photo", "outfit", "culture", "nominated_by", "contact", "consent"]
        labels = {
            "name": "Nominee's name or username",
            "outfit": "What they are wearing",
            "nominated_by": "Your name",
            "contact": "Your phone or email",
        }
        help_texts = {
            "name": "For example Selam or @selam.t, exactly as it should appear",
            "contact": "Only coordinators see this, in case they need to check the nomination.",
        }

    def clean_photo(self):
        photo = self.cleaned_data["photo"]
        if photo.size > 15 * MB:
            raise forms.ValidationError("This photo is too large. The limit is 15 MB.")
        try:
            return shrink_photo(photo)
        except Exception:
            raise forms.ValidationError("This photo could not be read. Try a JPG or PNG.")

    def save(self, commit=True):
        nominee = super().save(commit=False)
        nominee.status = Nominee.PENDING
        if commit:
            nominee.save()
        return nominee
