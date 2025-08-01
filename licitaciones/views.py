from django.shortcuts import render
from django.conf import settings
from collections import Counter
from .forms import FilterForm
from .models import Licitacion
from django.http import JsonResponse

def test(request):
    return render(request, "panels_test.html", {})

def panels(request):
    # EVENTUALLY SHOULD BE LICITACIONES FROM SPECIFIC USER
    licitaciones = Licitacion.objects.all()
    gastos_per_categoria_abierta = {}
    gastos_per_categoria_cerrada = {}
    gastos_per_categoria_finalizada = {}
    data = Counter()
    data_abierta = Counter()
    data_cerrada = Counter()
    data_finalizada = Counter()


    if request.method == "GET":
        form = FilterForm()
        for licitacion in licitaciones:
            for categoria in licitacion.categorias.all():
                data[categoria.nombre] += 1
        for key in data.keys():
            gastos_per_categoria_abierta[key] = 0
            gastos_per_categoria_cerrada[key] = 0
            gastos_per_categoria_finalizada[key] = 0
            data_abierta[key] = len(licitaciones.filter(categorias__nombre__in=[key], estado="ABIERTA").distinct())
            data_cerrada[key] = len(licitaciones.filter(categorias__nombre__in=[key], estado="CERRADA").distinct())
            data_finalizada[key] = len(licitaciones.filter(categorias__nombre__in=[key], estado="FINALIZADA").distinct())

        for key in data.keys():
            for licitacion in licitaciones.filter(categorias__nombre__in=[key], estado="ABIERTA").distinct():
                gastos_per_categoria_abierta[key] += licitacion.precio_total
            for licitacion in licitaciones.filter(categorias__nombre__in=[key], estado="CERRADA").distinct():
                gastos_per_categoria_cerrada[key] += licitacion.precio_total
            for licitacion in licitaciones.filter(categorias__nombre__in=[key], estado="FINALIZADA").distinct():
                gastos_per_categoria_finalizada[key] += licitacion.precio_total

        context = {
            "gastos_per_categoria_abierta": gastos_per_categoria_abierta,
            "gastos_per_categoria_cerrada": gastos_per_categoria_cerrada,
            "gastos_per_categoria_finalizada": gastos_per_categoria_finalizada,
            "licitaciones_per_categoria": dict(data),
            "licitaciones_per_categoria_abierta": dict(data_abierta),
            "licitaciones_per_categoria_cerrada": dict(data_cerrada),
            "licitaciones_per_categoria_finalizada": dict(data_finalizada),
            "form": form
        }
        return render(request, "panels.html", context)
    if request.htmx:
        form = FilterForm(request.POST)
        if form.is_valid():
            categorias = form.cleaned_data.get("categories")
            if categorias:
                for categoria in categorias:
                    gastos_per_categoria_abierta[categoria] = 0
                    gastos_per_categoria_cerrada[categoria] = 0
                    gastos_per_categoria_finalizada[categoria] = 0
                    data_abierta[categoria] = len(licitaciones.filter(categorias__nombre__in=[categoria], estado="ABIERTA").distinct())
                    data_cerrada[categoria] = len(licitaciones.filter(categorias__nombre__in=[categoria], estado="CERRADA").distinct())
                    data_finalizada[categoria] = len(licitaciones.filter(categorias__nombre__in=[categoria], estado="FINALIZADA").distinct())
                    for licitacion in licitaciones:
                        if licitacion.categorias.filter(nombre=categoria):
                            data[categoria] += 1

                for categoria in categorias:
                    for licitacion in licitaciones.filter(categorias__nombre__in=[categoria], estado="ABIERTA").distinct():
                        gastos_per_categoria_abierta[categoria] += licitacion.precio_total
                    for licitacion in licitaciones.filter(categorias__nombre__in=[categoria], estado="CERRADA").distinct():
                        gastos_per_categoria_cerrada[categoria] += licitacion.precio_total
                    for licitacion in licitaciones.filter(categorias__nombre__in=[categoria], estado="FINALIZADA").distinct():
                        gastos_per_categoria_finalizada[categoria] += licitacion.precio_total
        context = {
                "gastos_per_categoria_abierta": gastos_per_categoria_abierta,
                "gastos_per_categoria_cerrada": gastos_per_categoria_cerrada,
                "gastos_per_categoria_finalizada": gastos_per_categoria_finalizada,
                "licitaciones_per_categoria": dict(data),
                "licitaciones_per_categoria_abierta": dict(data_abierta),
                "licitaciones_per_categoria_cerrada": dict(data_cerrada),
                "licitaciones_per_categoria_finalizada": dict(data_finalizada),
            }
        return render(request, "partials/graph.html", context)
1
