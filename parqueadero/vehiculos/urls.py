from rest_framework import routers
from .api import VehiculoViewSet        

router=  routers.DefaultRouter()

router.register('api/vehiculos', VehiculoViewSet, 'Vehiculo')
urlpatterns = router.urls
