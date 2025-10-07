from django.contrib import admin
from .models import Vehiculo

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'marca', 'hora_entrada', 'hora_salida', 'tarifa', 'total_pagar')
    search_fields = ('placa', 'marca')
    list_filter = ('hora_entrada', 'hora_salida')

