from rest_framework import viewsets, permissions, decorators, response
from rest_framework.permissions import IsAuthenticated
from .models import Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho
from .serializers import (
    ClienteSerializer, CargaSerializer, VehiculoSerializer, AeronaveSerializer,
    ConductorSerializer, PilotoSerializer, RutaSerializer, DespachoSerializer,
)
from .filters import RutaFilter, CargaFilter, DespachoFilter
from .permissions import IsStaffOrReadOnly

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    filterset_fields = ["razon_social", "rut"]
    search_fields = ["razon_social", "rut"]

class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.select_related("cliente").all()
    serializer_class = CargaSerializer
    filterset_class = CargaFilter
    search_fields = ["descripcion", "cliente__razon_social"]

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    search_fields = ["patente", "marca", "modelo"]

class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    search_fields = ["matricula", "fabricante", "modelo"]

class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [IsStaffOrReadOnly]
    search_fields = ["nombre", "rut", "licencia_clase"]

class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [IsStaffOrReadOnly]
    search_fields = ["nombre", "rut"]

class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    filterset_class = RutaFilter
    search_fields = ["codigo", "origen", "destino"]

class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.select_related("ruta", "vehiculo", "aeronave", "carga").all()
    serializer_class = DespachoSerializer
    filterset_class = DespachoFilter
    search_fields = ["ruta__codigo", "carga__descripcion"]

    def get_permissions(self):
        # Registrar nuevos despachos: requiere autenticación (create)
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAuthenticated()]
        return [permissions.AllowAny()]

    @decorators.action(detail=False, methods=["get"], permission_classes=[IsAuthenticated])
    def informe_cargas(self, request):
        """Informe simple: total de despachos por tipo de carga."""
        data = (
            Despacho.objects
            .select_related("carga")
            .values("carga__tipo")
            .order_by("carga__tipo")
        )
        # Conteo manual
        cont = {}
        for row in data:
            key = row["carga__tipo"]
            cont[key] = cont.get(key, 0) + 1
        return response.Response(cont)

    @decorators.action(detail=False, methods=["get"], permission_classes=[IsAuthenticated])
    def informe_rutas(self, request):
        """Informe simple: conteo de despachos por ruta."""
        data = (
            Despacho.objects
            .select_related("ruta")
            .values("ruta__codigo")
            .order_by("ruta__codigo")
        )
        cont = {}
        for row in data:
            key = row["ruta__codigo"]
            cont[key] = cont.get(key, 0) + 1
        return response.Response(cont)