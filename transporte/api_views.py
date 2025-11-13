from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.contrib.auth import get_user_model

from .models import (
    Cliente, Carga, Vehiculo, Aeronave,
    Conductor, Piloto, Ruta, Despacho
)
from .serializers import (
    ClienteSerializer, CargaSerializer, VehiculoSerializer, AeronaveSerializer,
    ConductorSerializer, PilotoSerializer, RutaSerializer, DespachoSerializer,
    UserSerializer
)

User = get_user_model()

# ---------- Base ----------
class BaseViewSet(viewsets.ModelViewSet):
    """
    Base para ViewSets de la API:
    - Autenticación requerida (JWT/Session)
    - Filtros, búsquedas y ordering activados
    """
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]


# ---------- ViewSets de modelos ----------
class ClienteViewSet(BaseViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    search_fields = ["rut", "razon_social", "contacto", "email"]
    ordering_fields = ["razon_social", "rut"]
    ordering = ["razon_social"]

class VehiculoViewSet(BaseViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    search_fields = ["patente", "marca", "modelo"]
    ordering_fields = ["anio", "capacidad_kg", "patente"]
    ordering = ["patente"]

class AeronaveViewSet(BaseViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    search_fields = ["matricula", "fabricante", "modelo"]
    ordering_fields = ["anio", "capacidad_kg", "matricula"]
    ordering = ["matricula"]

class ConductorViewSet(BaseViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    search_fields = ["rut", "nombre", "licencia_clase"]
    ordering_fields = ["nombre", "licencia_vigencia"]
    ordering = ["nombre"]

class PilotoViewSet(BaseViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    search_fields = ["rut", "nombre"]
    ordering_fields = ["nombre", "licencia_vigencia"]
    ordering = ["nombre"]

class RutaViewSet(BaseViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    filterset_fields = ["tipo_transporte"]
    search_fields = ["codigo", "origen", "destino"]
    ordering_fields = ["codigo", "distancia_km", "duracion_estimada_h"]
    ordering = ["codigo"]

class CargaViewSet(BaseViewSet):
    queryset = Carga.objects.select_related("cliente")
    serializer_class = CargaSerializer
    filterset_fields = ["tipo", "cliente"]
    search_fields = ["descripcion", "cliente__razon_social"]
    ordering_fields = ["peso_kg", "valor_declarado"]
    ordering = ["-peso_kg"]

class DespachoViewSet(BaseViewSet):
    queryset = Despacho.objects.select_related("ruta", "vehiculo", "aeronave", "carga", "conductor", "piloto")
    serializer_class = DespachoSerializer
    filterset_fields = ["estado", "ruta", "vehiculo", "aeronave", "carga"]
    search_fields = ["ruta__codigo", "carga__descripcion"]
    ordering_fields = ["fecha_salida", "fecha_llegada_estimada"]
    ordering = ["-fecha_salida"]


# ---------- Usuarios (solo admin) ----------
class UserViewSet(BaseViewSet):
    """
    CRUD de usuarios vía API (requiere admin).
    """
    queryset = User.objects.all().order_by("username")
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]  # Solo admin
    search_fields = ["username", "email", "first_name", "last_name"]
    ordering_fields = ["username", "date_joined"]
    ordering = ["username"]
