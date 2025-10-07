from django.db import models

class Vehiculo(models.Model):
    placa = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=50)
    hora_entrada = models.DateTimeField(auto_now_add=True)
    hora_salida = models.DateTimeField(null=True, blank=True)
    tarifa = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    total_pagar = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    class Meta:
        ordering = ['-hora_entrada']

    def __str__(self):
        return self.placa

