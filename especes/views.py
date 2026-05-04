from django.shortcuts import render, get_object_or_404
from .models import Espece
from bassins.models import Bassin

def home(request):
    return render(request, 'home.html')

def index(request):
    especes = Espece.objects.all()
    return render(request, 'especes/index.html', {'especes': especes})

def detail(request, espece_id):
    espece = get_object_or_404(Espece, id=espece_id)
    return render(request, 'especes/detail.html', {'espece': espece})

def recherche(request):
    especes = Espece.objects.all()
    bassins = Bassin.objects.all()

    nom     = request.GET.get('nom', '')
    bassin  = request.GET.get('bassin', '')
    eau     = request.GET.get('eau', '')
    origine = request.GET.get('origine', '')
    statut  = request.GET.get('statut', '')

    if nom:
        especes = especes.filter(nom_commun__icontains=nom)
    if bassin:
        especes = especes.filter(bassin__id=bassin)
    if eau:
        especes = especes.filter(bassin__type_eau=eau)
    if origine:
        especes = especes.filter(origine__icontains=origine)
    if statut:
        especes = especes.filter(statut=statut)

    contexte = {
        'especes'   : especes,
        'bassins'   : bassins,
        'statuts'   : Espece.STATUTS,
        'types_eau' : [('Douce','Douce'),('Saumâtre','Saumâtre'),('Salée','Salée')],
    }
    return render(request, 'especes/recherche.html', contexte)