from django.shortcuts import render
from django.db.models import Avg, Min, Max, Sum
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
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


# Reforzamiento 02 - 1. Películas por duración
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


# Reforzamiento 02 - 2. Estadísticas del cine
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


# Reforzamiento 03 - 1. Listado y búsqueda de películas (CBV)
class PeliculaListView(ListView):
    model = Pelicula
    template_name = 'cine/pelicula_list.html'
    context_object_name = 'peliculas'

    def get_queryset(self):
        queryset = Pelicula.objects.all().order_by('titulo')
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(titulo__icontains=q)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        context['total'] = context['peliculas'].count()
        return context


# Reforzamiento 03 - 2. Mantenimiento CRUD de películas (CBV)
class PeliculaDetailView(DetailView):
    model = Pelicula
    template_name = 'cine/pelicula_detail.html'
    context_object_name = 'pelicula'


class PeliculaCreateView(CreateView):
    model = Pelicula
    fields = ['titulo', 'genero', 'duracion', 'clasificacion']
    template_name = 'cine/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_form'] = 'Registrar película'
        return context


class PeliculaUpdateView(UpdateView):
    model = Pelicula
    fields = ['titulo', 'genero', 'duracion', 'clasificacion']
    template_name = 'cine/pelicula_form.html'
    success_url = reverse_lazy('pelicula_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_form'] = 'Editar película'
        return context


class PeliculaDeleteView(DeleteView):
    model = Pelicula
    template_name = 'cine/pelicula_confirm_delete.html'
    context_object_name = 'pelicula'
    success_url = reverse_lazy('pelicula_list')


# Reforzamiento 03 - 3. Clasificación de funciones con CBV (ListView)
class FuncionesEconomicasView(ListView):
    model = Funcion
    template_name = 'cine/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return (
            Funcion.objects.select_related('pelicula', 'sala')
            .filter(precio__lte=15, estado='Activa')
            .order_by('precio')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones Económicas (≤ S/ 15.00 - Activas)'
        context['total'] = context['funciones'].count()
        return context


class FuncionesPremiumView(ListView):
    model = Funcion
    template_name = 'cine/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return (
            Funcion.objects.select_related('pelicula', 'sala')
            .filter(precio__gt=15, estado='Activa')
            .order_by('-precio')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones Premium (> S/ 15.00 - Activas)'
        context['total'] = context['funciones'].count()
        return context


class FuncionesNoDisponiblesView(ListView):
    model = Funcion
    template_name = 'cine/funciones_list.html'
    context_object_name = 'funciones'

    def get_queryset(self):
        return (
            Funcion.objects.select_related('pelicula', 'sala')
            .exclude(estado='Activa')
            .order_by('fecha_hora')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Funciones No Disponibles (Excluye Activas)'
        context['total'] = context['funciones'].count()
        return context