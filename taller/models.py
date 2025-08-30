from django.db import models
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
import datetime

def get_next_year():
    return datetime.date.today().year + 1

class Mecanico(models.Model):
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=50)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Vehiculo(models.Model):
    patente_validator = RegexValidator(
        regex=r'^[A-Z]{2,4}[0-9]{2,4}$|',
        message="La patente debe tener un formato como 'AA123BB' o 'A123'"
    )
    patente = models.CharField(max_length=10, unique=True, validators=[patente_validator])
    modelo = models.CharField(max_length=100)
    año = models.IntegerField(
        validators=[MinValueValidator(1900), MaxValueValidator(get_next_year())]
    )
    dueño = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.modelo} ({self.patente})"

class Procedimiento(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    mecanico = models.ForeignKey(Mecanico, on_delete=models.CASCADE, related_name='procedimientos')
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.CASCADE, related_name='procedimientos')

    def __str__(self):
        return self.nombre