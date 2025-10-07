from vehiculos.models import Vehiculo
from rest_framework import viewsets, permissions
from .serializers import VehiculoSerializer

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = VehiculoSerializer
