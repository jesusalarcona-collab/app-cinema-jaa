from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_cartelera, name='lista_cartelera'),
]