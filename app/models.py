from django.db import models

# Create your models here.
class Auteur(models.Model):
    nom = models.CharField(max_length=100);
    prenom = models.CharField(max_length=100);

    def __str__(self):
        return self.nom

class Livre(models.Model):
    titre = models.CharField(max_length=100);
    annee = models.IntegerField();
    auteur = models.ForeignKey(
        Auteur,
        related_name = "auteurs",
        on_delete=models.CASCADE,
        blank=True,
    )

    def __str__(self):
        return self.titre

class Lecteur(models.Model):
    nom = models.CharField(max_length=100);
    livres = models.ManyToManyField(
        Livre,
        related_name="livres",
        blank=True,
    )

    def __str__(self):
        return self.nom