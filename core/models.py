from django.db import models
from django.contrib.auth.models import User

class Equipo(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100)
    responsable = models.CharField(max_length=100, blank=True)
    ESTADOS = (('operativo','Operativo'),('reparacion','En reparación'))
    estado = models.CharField(max_length=20, choices=ESTADOS, default='operativo')
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class Repuesto(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    stock = models.PositiveIntegerField(default=0)
    minimo = models.PositiveIntegerField(default=0)

    def bajo_stock(self):
        return self.stock <= self.minimo

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"

class Ticket(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='tickets')
    diagnostico = models.CharField(max_length=255)
    repuesto = models.ForeignKey(Repuesto, on_delete=models.SET_NULL, null=True, blank=True)
    cantidad = models.PositiveIntegerField(default=0)
    asignado_a = models.CharField(max_length=100)
    ESTADOS = (('abierto','Abierto'),('cerrado','Cerrado'))
    estado = models.CharField(max_length=20, choices=ESTADOS, default='abierto')
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.codigo
