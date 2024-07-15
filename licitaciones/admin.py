from django.contrib import admin
from .models import Licitacion, Categoria

# Register your models here.

admin.site.register(Categoria)
admin.site.register(Licitacion)
