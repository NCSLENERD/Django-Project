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

	path("supprimer_auteur/<int:pk>/", views.supprimer_auteur, name="supprimer_auteur"),
    path("supprimer_livre/<int:pk>/", views.supprimer_livre, name="supprimer_livre"),
    path("supprimer_lecteur/<int:pk>/", views.supprimer_lecteur, name="supprimer_lecteur"),
]