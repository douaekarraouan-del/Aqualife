from django.contrib import admin
from .models import Bassin

admin.site.site_header = "AquaLife Administration"
admin.site.site_title  = "AquaLife Admin"
admin.site.index_title = "Gestion AquaLife"

class BassinAdmin(admin.ModelAdmin):
    list_display  = ('id', 'nom_bassin', 'type_eau', 'volume_litres',
                     'temperature_actuelle', 'ph_actuel')
    search_fields = ('nom_bassin', 'type_eau')
    list_filter   = ('type_eau',)

admin.site.register(Bassin, BassinAdmin)