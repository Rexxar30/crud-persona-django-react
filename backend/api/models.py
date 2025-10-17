from django.db import models

class Persona(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    edad = models.IntegerField()
    email = models.EmailField(blank=True, null=True)  # Nuevo campo: email, opcional
    telefono = models.CharField(max_length=15, blank=True, null=True)  # Nuevo campo: teléfono, opcional
    
    def __str__(self):
        return f"{self.nombre} {self.apellido}"