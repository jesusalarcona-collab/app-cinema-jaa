from django.contrib import admin
from .models import Sala, Funcion


@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad')
    search_fields = ('nombre',)
    ordering = ('nombre',)


@admin.register(Funcion)
class FuncionAdmin(admin.ModelAdmin):
    list_display = ('pelicula', 'sala', 'fecha_hora', 'precio', 'estado')
    list_filter = ('estado', 'fecha_hora')
    ordering = ('fecha_hora',)