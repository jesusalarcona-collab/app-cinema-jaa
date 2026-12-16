from django.db import models
from cartelera.models import Pelicula


class Sala(models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.nombre} (Cap. {self.capacidad})"


class Funcion(models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fecha_hora = models.DateTimeField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.pelicula.titulo} - {self.sala.nombre} ({self.fecha_hora:%d/%m/%Y %H:%M})"
