from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("quiz/<int:category_id>/", views.quiz, name="quiz"),
    path("result/<int:attempt_id>/", views.result, name="result"),
    path("history/", views.history, name="history"),
]
