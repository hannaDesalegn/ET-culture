from django.urls import path

from . import views

app_name = "exhibit"

urlpatterns = [
    path("", views.home, name="home"),
    path("culture/<slug:slug>/", views.culture_detail, name="culture"),
    path("gallery/", views.gallery, name="gallery"),
    path("quiz/", views.quiz, name="quiz"),
    path("submit/", views.submit, name="submit"),
    path("submit/thanks/", views.thanks, name="thanks"),
    path("slideshow/", views.slideshow, name="slideshow"),
    path("vote/", views.vote, name="vote"),
    path("vote/<int:pk>/", views.cast_vote, name="cast_vote"),
    path("vote/nominate/", views.nominate, name="nominate"),
    path("vote/board/", views.vote_board, name="vote_board"),
]
