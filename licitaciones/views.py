from django.shortcuts import render
from collections import Counter
from .models import Licitacion

# Create your views here.


def panels(request):
    data = Counter()
    licitaciones = Licitacion.objects.all()

    for licitacion in licitaciones:
        for categoria in licitacion.categorias.all():
            data[categoria.nombre] += 1

    gastos_per_categoria = {}

    for key in data.keys():
        gastos_per_categoria[key] = 0
        for licitacion in licitaciones.filter(
            categorias__nombre=key, estado="FINALIZADA"
        ):
            gastos_per_categoria[key] += licitacion.precio_total

    context = {
        "licitaciones_per_categoria": dict(data),
        "gastos_per_categoria": gastos_per_categoria,
    }
    return render(request, "panels.html", context)
