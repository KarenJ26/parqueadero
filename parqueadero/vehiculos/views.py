from django.shortcuts import render, redirect
from .models import Vehiculo
from .forms import VehiculoForm

def vehiculo_list_create(request):
    form = VehiculoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('vehiculos:vehiculo_list')
    vehiculos = Vehiculo.objects.all()
    return render(request, 'vehiculo_list.html', {'form': form, 'vehiculos': vehiculos})

