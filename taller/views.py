from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Mecanico, Vehiculo, Procedimiento
from .forms import MecanicoForm, VehiculoForm, ProcedimientoForm

# Vistas para Mecanico
class MecanicoListView(ListView):
    model = Mecanico

class MecanicoCreateView(CreateView):
    model = Mecanico
    form_class = MecanicoForm
    success_url = reverse_lazy('mecanico_list')

class MecanicoUpdateView(UpdateView):
    model = Mecanico
    form_class = MecanicoForm
    success_url = reverse_lazy('mecanico_list')

class MecanicoDeleteView(DeleteView):
    model = Mecanico
    success_url = reverse_lazy('mecanico_list')

# Vistas para Vehiculo
class VehiculoListView(ListView):
    model = Vehiculo

class VehiculoCreateView(CreateView):
    model = Vehiculo
    form_class = VehiculoForm
    success_url = reverse_lazy('vehiculo_list')

class VehiculoUpdateView(UpdateView):
    model = Vehiculo
    form_class = VehiculoForm
    success_url = reverse_lazy('vehiculo_list')

class VehiculoDeleteView(DeleteView):
    model = Vehiculo
    success_url = reverse_lazy('vehiculo_list')

# Vistas para Procedimiento
class ProcedimientoListView(ListView):
    model = Procedimiento

class ProcedimientoCreateView(CreateView):
    model = Procedimiento
    form_class = ProcedimientoForm
    success_url = reverse_lazy('procedimiento_list')

class ProcedimientoUpdateView(UpdateView):
    model = Procedimiento
    form_class = ProcedimientoForm
    success_url = reverse_lazy('procedimiento_list')

class ProcedimientoDeleteView(DeleteView):
    model = Procedimiento
    success_url = reverse_lazy('procedimiento_list')