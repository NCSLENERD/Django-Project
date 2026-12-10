from django.shortcuts import render , redirect , get_object_or_404

from .models import Auteur, Livre, Lecteur
from .forms import AuteurForm, LivreForm, LecteurForm

# Create your views here.

def livre(request):
    livres = (
        Livre.objects
        .prefetch_related("auteur")
        .order_by("id")
    )

    return render(
        request,
        "app/livre.html",
        {"livres": livres},
    )

def auteur(request):
    auteurs = (
        Auteur.objects
        .order_by("id")
    )
    
    return render(
        request,
        "app/auteur.html",
        {"auteurs": auteurs},
    )

def lecteur(request):
    lecteurs = (
        Lecteur.objects
        .prefetch_related("livres")
        .order_by("id")
    )
    
    return render(
        request,
        "app/lecteur.html",
        {"lecteurs": lecteurs},
    )

def auteur_create(request):
    if request.method == "POST":
        form = AuteurForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("app:auteur")
    else:
        form = AuteurForm()

    return render(
        request,
        "app/auteur_form.html",
        {"form": form},
    )

def livre_create(request):
    if request.method == "POST":
        form = LivreForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("app:livre")
    else:
        form = LivreForm()

    return render(
        request,
        "app/livre_form.html",
        {"form": form},
    )

def lecteur_create(request):
    if request.method == "POST":
        form = LecteurForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("app:lecteur")
    else:
        form = LecteurForm()

    return render(
        request,
        "app/lecteur_form.html",
        {"form": form},
    )

def supprimer_auteur(request, pk):
    get_object_or_404(Auteur, pk=pk).delete()
    return redirect("app:auteur")

def supprimer_livre(request, pk):
    get_object_or_404(Livre, pk=pk).delete()
    return redirect("app:livre")

def supprimer_lecteur(request, pk):
    get_object_or_404(Lecteur, pk=pk).delete()
    return redirect("app:lecteur")
