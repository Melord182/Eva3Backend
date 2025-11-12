from django import forms
from .models import Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = "__all__"

class CargaForm(forms.ModelForm):
    class Meta:
        model = Carga
        fields = "__all__"

class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = "__all__"

class AeronaveForm(forms.ModelForm):
    class Meta:
        model = Aeronave
        fields = "__all__"

class ConductorForm(forms.ModelForm):
    class Meta:
        model = Conductor
        fields = "__all__"

class PilotoForm(forms.ModelForm):
    class Meta:
        model = Piloto
        fields = "__all__"

class RutaForm(forms.ModelForm):
    class Meta:
        model = Ruta
        fields = "__all__"

class DespachoForm(forms.ModelForm):
    class Meta:
        model = Despacho
        fields = "__all__"