from django.db import models
from django.db.models import DateField
from django.conf import settings

# Create your models here.


def get_status():
    return {i: i for i in settings.STATUS}


class Categoria(models.Model):
    nombre = models.CharField(max_length=50)

    class Meta:
        verbose_name = "categoria"
        verbose_name_plural = "categorias"

    def __str__(self):
        return self.nombre


class Licitacion(models.Model):
    titulo = models.CharField(max_length=30)
    categorias = models.ManyToManyField(Categoria)
    precio_total = models.IntegerField()
    start_date = models.DateField(auto_now=True)
    creation_date = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=get_status, default="ABIERTA")

    class Meta:
        verbose_name = "licitacion"
        verbose_name_plural = "licitaciones"

    def __str__(self):
        return self.titulo
