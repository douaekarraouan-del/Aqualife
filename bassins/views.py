from django.shortcuts import render, get_object_or_404
from .models import Bassin

def index(request):
    bassins = Bassin.objects.all()
    print("NOMBRE DE BASSINS:", bassins.count())
    return render(request, 'bassins/index.html', {'bassins': bassins})

def detail(request, bassin_id):
    bassin = get_object_or_404(Bassin, id=bassin_id)
    return render(request, 'bassins/detail.html', {'bassin': bassin})