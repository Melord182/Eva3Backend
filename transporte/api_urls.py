from rest_framework.routers import DefaultRouter
from .api_views import (
    ClienteViewSet, VehiculoViewSet, AeronaveViewSet,
    ConductorViewSet, PilotoViewSet, RutaViewSet,
    CargaViewSet, DespachoViewSet, UserViewSet
)

router = DefaultRouter()
router.register(r"clientes",    ClienteViewSet,   basename="api_cliente")
router.register(r"vehiculos",   VehiculoViewSet,  basename="api_vehiculo")
router.register(r"aeronaves",   AeronaveViewSet,  basename="api_aeronave")
router.register(r"conductores", ConductorViewSet, basename="api_conductor")
router.register(r"pilotos",     PilotoViewSet,    basename="api_piloto")
router.register(r"rutas",       RutaViewSet,      basename="api_ruta")
router.register(r"cargas",      CargaViewSet,     basename="api_carga")
router.register(r"despachos",   DespachoViewSet,  basename="api_despacho")

# Usuarios (solo admin)
router.register(r"users",       UserViewSet,      basename="api_user")

urlpatterns = router.urls
