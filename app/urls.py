from django.urls import path
from . import views

app_name = "app"

urlpatterns = [
    path("", views.livre, name="livre"),
    path("auteurs/", views.auteur, name="auteur"),
    path("lecteurs/", views.lecteur, name="lecteur"),

    path("auteur_form/", views.auteur_create, name="auteur_form"),
    path("livre_form/", views.livre_create, name="livre_form"),
    path("lecteur_form/", views.lecteur_create, name="lecteur_form"),
]