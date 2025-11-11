from django import forms
from .models import Equipo, Repuesto, Ticket

class EquipoForm(forms.ModelForm):
    class Meta:
        model = Equipo
        fields = ['codigo','nombre','ubicacion','responsable','estado']

class RepuestoForm(forms.ModelForm):
    class Meta:
        model = Repuesto
        fields = ['codigo','nombre','stock','minimo']

class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['equipo','diagnostico','repuesto','cantidad','asignado_a','estado']
