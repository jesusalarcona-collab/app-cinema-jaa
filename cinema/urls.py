from django.contrib import admin
from django.urls import path, include
from cartelera import views as cartelera_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cartelera/', include('cartelera.urls')),
    path('peliculas/por-duracion/', cartelera_views.peliculas_por_duracion, name='peliculas_por_duracion'),
    path('cine/estadisticas/', cartelera_views.cine_estadisticas, name='cine_estadisticas'),

    # 1 y 2. CBV y CRUD de películas
    path('peliculas/', cartelera_views.PeliculaListView.as_view(), name='pelicula_list'),
    path('peliculas/crear/', cartelera_views.PeliculaCreateView.as_view(), name='pelicula_create'),
    path('peliculas/<int:pk>/', cartelera_views.PeliculaDetailView.as_view(), name='pelicula_detail'),
    path('peliculas/<int:pk>/editar/', cartelera_views.PeliculaUpdateView.as_view(), name='pelicula_update'),
    path('peliculas/<int:pk>/eliminar/', cartelera_views.PeliculaDeleteView.as_view(), name='pelicula_delete'),

    # 3. Clasificación de funciones con CBV
    path('funciones/economicas/', cartelera_views.FuncionesEconomicasView.as_view(), name='funciones_economicas'),
    path('funciones/premium/', cartelera_views.FuncionesPremiumView.as_view(), name='funciones_premium'),
    path('funciones/no-disponibles/', cartelera_views.FuncionesNoDisponiblesView.as_view(), name='funciones_no_disponibles'),
]