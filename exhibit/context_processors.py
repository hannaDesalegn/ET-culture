from django.conf import settings


def features(request):
    return {"show_quiz": settings.SHOW_QUIZ}
