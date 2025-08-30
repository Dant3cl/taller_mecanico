from django import forms
from .models import Mecanico, Vehiculo, Procedimiento

class MecanicoForm(forms.ModelForm):
    class Meta:
        model = Mecanico
        fields = ['nombre', 'contacto', 'especialidad']

class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = ['patente', 'modelo', 'año', 'dueño']

class ProcedimientoForm(forms.ModelForm):
    class Meta:
        model = Procedimiento
        fields = ['nombre', 'descripcion', 'mecanico', 'vehiculo']
