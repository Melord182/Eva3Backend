import django_filters as df
from .models import Ruta, Carga, Despacho

class RutaFilter(df.FilterSet):
    class Meta:
        model = Ruta
        fields = {"tipo_transporte": ["exact"], "origen": ["icontains"], "destino": ["icontains"]}

class CargaFilter(df.FilterSet):
    class Meta:
        model = Carga
        fields = {"tipo": ["exact"], "cliente__razon_social": ["icontains"]}

class DespachoFilter(df.FilterSet):
    class Meta:
        model = Despacho
        fields = {"estado": ["exact"], "ruta__codigo": ["icontains"], "carga__cliente__razon_social": ["icontains"]}