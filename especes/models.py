from django.db import models

# Create your models here.

from django.db import models
from bassins.models import Bassin

class Espece(models.Model):
    STATUTS = [
        ('Protégée', 'Protégée'),
        ('En danger', 'En danger'),
        ('Vulnérable', 'Vulnérable'),
        ('Commun', 'Commun'),
    ]
    nom_commun         = models.CharField(max_length=200)
    nom_scientifique   = models.CharField(max_length=200)
    famille            = models.CharField(max_length=200)
    origine            = models.CharField(max_length=200)
    statut             = models.CharField(max_length=20, choices=STATUTS)
    temperature_ideale = models.FloatField()
    ph_requis          = models.FloatField()
    derniere_mesure    = models.DateTimeField()
    bassin             = models.ManyToManyField(Bassin, related_name='especes')

    def __str__(self):
        return self.nom_commun

    def alerte_temperature(self):
        for b in self.bassin.all():
            if abs(b.temperature_actuelle - self.temperature_ideale) > 2:
                return True
        return False

    def alerte_ph(self):
        for b in self.bassin.all():
            if abs(b.ph_actuel - self.ph_requis) > 0.5:
                return True
        return False
