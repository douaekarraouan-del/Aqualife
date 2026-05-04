from django.db import models

# Create your models here.

from django.db import models

class Bassin(models.Model):
    TYPES_EAU = [
        ('Douce', 'Douce'),
        ('Saumâtre', 'Saumâtre'),
        ('Salée', 'Salée'),
    ]
    nom_bassin            = models.CharField(max_length=200)
    volume_litres         = models.FloatField()
    type_eau              = models.CharField(max_length=20, choices=TYPES_EAU)
    temperature_actuelle  = models.FloatField()
    ph_actuel             = models.FloatField()

    def __str__(self):
        return self.nom_bassin

    def badge_type_eau(self):
        return self.type_eau
    
    
