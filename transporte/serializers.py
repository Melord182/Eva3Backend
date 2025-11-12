from rest_framework import serializers
from .models import Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = "__all__"

class CargaSerializer(serializers.ModelSerializer):
    cliente_razon = serializers.CharField(source="cliente.razon_social", read_only=True)
    class Meta:
        model = Carga
        fields = "__all__"

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = "__all__"

class AeronaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aeronave
        fields = "__all__"

class ConductorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conductor
        fields = "__all__"

class PilotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Piloto
        fields = "__all__"

class RutaSerializer(serializers.ModelSerializer):
    tipo_transporte_display = serializers.CharField(source="get_tipo_transporte_display", read_only=True)
    class Meta:
        model = Ruta
        fields = "__all__"

class DespachoSerializer(serializers.ModelSerializer):
    estado_display = serializers.CharField(source="get_estado_display", read_only=True)

    class Meta:
        model = Despacho
        fields = "__all__"

    def validate(self, attrs):
        # Reutiliza las validaciones de modelo llamando a clean()
        instance = Despacho(**attrs)
        instance.clean()
        return attrs