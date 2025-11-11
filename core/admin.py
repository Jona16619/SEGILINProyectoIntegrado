from django.contrib import admin
from .models import Equipo, Repuesto, Ticket

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'ubicacion', 'responsable', 'estado')

@admin.register(Repuesto)
class RepuestoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'stock', 'minimo')

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'equipo', 'diagnostico', 'repuesto', 'cantidad', 'asignado_a', 'estado')
