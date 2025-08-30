from django.urls import path
from .views import (
    MecanicoListView, MecanicoCreateView, MecanicoUpdateView, MecanicoDeleteView,
    VehiculoListView, VehiculoCreateView, VehiculoUpdateView, VehiculoDeleteView,
    ProcedimientoListView, ProcedimientoCreateView, ProcedimientoUpdateView, ProcedimientoDeleteView
)

urlpatterns = [
    path('', VehiculoListView.as_view(), name='home'), # Vista principal
    # URLs de Mecanicos
    path('mecanicos/', MecanicoListView.as_view(), name='mecanico_list'),
    path('mecanicos/nuevo/', MecanicoCreateView.as_view(), name='mecanico_create'),
    path('mecanicos/<int:pk>/editar/', MecanicoUpdateView.as_view(), name='mecanico_update'),
    path('mecanicos/<int:pk>/eliminar/', MecanicoDeleteView.as_view(), name='mecanico_delete'),
    # URLs de Vehiculos
    path('vehiculos/', VehiculoListView.as_view(), name='vehiculo_list'),
    path('vehiculos/nuevo/', VehiculoCreateView.as_view(), name='vehiculo_create'),
    path('vehiculos/<int:pk>/editar/', VehiculoUpdateView.as_view(), name='vehiculo_update'),
    path('vehiculos/<int:pk>/eliminar/', VehiculoDeleteView.as_view(), name='vehiculo_delete'),
    # URLs de Procedimientos
    path('procedimientos/', ProcedimientoListView.as_view(), name='procedimiento_list'),
    path('procedimientos/nuevo/', ProcedimientoCreateView.as_view(), name='procedimiento_create'),
    path('procedimientos/<int:pk>/editar/', ProcedimientoUpdateView.as_view(), name='procedimiento_update'),
    path('procedimientos/<int:pk>/eliminar/', ProcedimientoDeleteView.as_view(), name='procedimiento_delete'),
]
