from django import forms
from .models import Cliente, Carga, Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm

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

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):
    """
    Form para crear usuarios desde la vista HTML.
    Incluye password1/password2 y campos básicos del User.
    """
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = (
            "username", "email", "first_name", "last_name",
            "is_active", "is_staff",  # puedes quitar estos si no quieres que el staff los edite
            "password1", "password2",
        )


class CustomUserChangeForm(UserChangeForm):
    """
    Form para editar usuarios desde la vista HTML.
    Oculta el campo 'password' del UserChangeForm original.
    """
    password = None  # ocultar field password readonly del form base

    class Meta:
        model = User
        fields = (
            "username", "email", "first_name", "last_name",
            "is_active", "is_staff",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Por si el form base agrega 'password' en algún contexto, lo retiramos.
        self.fields.pop("password", None)