from django import forms
from .models import Auteur, Livre, Lecteur

class AuteurForm(forms.ModelForm):
    class Meta:
        model = Auteur
        fields = ["nom","prenom"]

class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ["titre","annee","auteur"]

class LecteurForm(forms.ModelForm):
    class Meta:
        model = Lecteur
        fields = ["nom","livres"]