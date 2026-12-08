from pathlib import Path

from django.conf import settings

CSS = Path(__file__).resolve().parent / "static" / "exhibit" / "site.css"


def asset_version():
    """Changes whenever site.css changes, so phones never keep an old copy."""
    try:
        return str(int(CSS.stat().st_mtime))
    except OSError:
        return "1"


def features(request):
    return {"show_quiz": settings.SHOW_QUIZ, "asset_version": asset_version()}
