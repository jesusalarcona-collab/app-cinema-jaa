from django.contrib import admin
from .models import Entrada, SnackCompra


@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):
    list_display = ('funcion', 'asiento', 'vendido')
    search_fields = ('asiento',)
    list_filter = ('vendido',)


@admin.register(SnackCompra)
class SnackCompraAdmin(admin.ModelAdmin):
    list_display = ('entrada', 'producto', 'cantidad', 'precio_unitario')
    fields = ('entrada', 'producto', 'cantidad', 'precio_unitario')