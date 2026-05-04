from django.contrib import admin

# Register your models here.


from django.contrib import admin
from .models import Espece

class EspeceAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nom_commun', 'nom_scientifique', 
                     'famille', 'origine', 'statut',
                     'temperature_ideale', 'ph_requis',
                     'alerte_temperature', 'alerte_ph')
    search_fields = ('nom_commun', 'nom_scientifique', 'famille', 'origine')
    list_filter   = ('statut', 'bassin')

admin.site.register(Espece, EspeceAdmin)

