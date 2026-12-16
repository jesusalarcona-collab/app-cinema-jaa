from django.shortcuts import render
from django.db.models import Avg, Min, Max, Sum
from .models import Pelicula
from programacion.models import Funcion
from ventas.models import Entrada, SnackCompra


def lista_cartelera(request):
    peliculas = Pelicula.objects.all().order_by('titulo')
    funciones = Funcion.objects.select_related('pelicula', 'sala').order_by('fecha_hora')
    context = {
        'peliculas': peliculas,
        'funciones': funciones,
        'total_peliculas': peliculas.count(),
    }
    return render(request, 'cartelera/lista_cartelera.html', context)


# 1. Películas por duración
def peliculas_por_duracion(request):
    cortas = Pelicula.objects.filter(duracion__lt=90).order_by('duracion')
    medias = Pelicula.objects.filter(duracion__gte=90, duracion__lte=120).order_by('duracion')
    largas = Pelicula.objects.filter(duracion__gt=120).order_by('duracion')

    context = {
        'cortas': cortas,
        'total_cortas': cortas.count(),
        'medias': medias,
        'total_medias': medias.count(),
        'largas': largas,
        'total_largas': largas.count(),
    }
    return render(request, 'cine/peliculas_por_duracion.html', context)


# 2. Estadísticas del cine
def cine_estadisticas(request):
    stats_peliculas = Pelicula.objects.aggregate(
        duracion_promedio=Avg('duracion'),
        duracion_minima=Min('duracion'),
        duracion_maxima=Max('duracion'),
    )
    stats_funciones = Funcion.objects.aggregate(
        precio_promedio=Avg('precio'),
    )
    stats_snacks = SnackCompra.objects.aggregate(
        total_unidades_snacks=Sum('cantidad'),
    )

    context = {
        'total_peliculas': Pelicula.objects.count(),
        'duracion_promedio': stats_peliculas['duracion_promedio'] or 0,
        'duracion_minima': stats_peliculas['duracion_minima'] or 0,
        'duracion_maxima': stats_peliculas['duracion_maxima'] or 0,
        'total_funciones': Funcion.objects.count(),
        'precio_promedio': stats_funciones['precio_promedio'] or 0,
        'total_entradas': Entrada.objects.count(),
        'total_unidades_snacks': stats_snacks['total_unidades_snacks'] or 0,
    }
    return render(request, 'cine/cine_estadisticas.html', context)


# 3. Clasificación de funciones del cine
def funciones_economicas(request):
    funciones = (
        Funcion.objects.select_related('pelicula', 'sala')
        .filter(precio__lte=15, estado='Activa')
        .order_by('precio')
    )
    context = {
        'titulo': 'Funciones Económicas (≤ S/ 15.00 - Activas)',
        'funciones': funciones,
        'total': funciones.count(),
    }
    return render(request, 'cine/funciones_list.html', context)


def funciones_premium(request):
    funciones = (
        Funcion.objects.select_related('pelicula', 'sala')
        .filter(precio__gt=15, estado='Activa')
        .order_by('-precio')
    )
    context = {
        'titulo': 'Funciones Premium (> S/ 15.00 - Activas)',
        'funciones': funciones,
        'total': funciones.count(),
    }
    return render(request, 'cine/funciones_list.html', context)


def funciones_no_disponibles(request):
    funciones = (
        Funcion.objects.select_related('pelicula', 'sala')
        .exclude(estado='Activa')
        .order_by('fecha_hora')
    )
    context = {
        'titulo': 'Funciones No Disponibles (Excluye Activas)',
        'funciones': funciones,
        'total': funciones.count(),
    }
    return render(request, 'cine/funciones_list.html', context)