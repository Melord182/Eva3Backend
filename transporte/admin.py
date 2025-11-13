# transporte/admin.py
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import (
    Cliente, Carga, Vehiculo, Aeronave,
    Conductor, Piloto, Ruta, Despacho
)

User = get_user_model()

# ================== Inlines Despacho (corregidos) ==================
class DespachoInlineRuta(admin.TabularInline):
    model = Despacho
    fk_name = "ruta"
    extra = 0
    show_change_link = True
    fields = (
        "estado", "carga", "vehiculo", "aeronave", "conductor", "piloto",
        "fecha_salida", "fecha_llegada_estimada",
    )
    autocomplete_fields = ("carga", "vehiculo", "aeronave", "conductor", "piloto")

class DespachoInlineCarga(admin.TabularInline):
    model = Despacho
    fk_name = "carga"
    extra = 0
    show_change_link = True
    fields = (
        "estado", "ruta", "vehiculo", "aeronave", "conductor", "piloto",
        "fecha_salida", "fecha_llegada_estimada",
    )
    autocomplete_fields = ("ruta", "vehiculo", "aeronave", "conductor", "piloto")

class DespachoInlineVehiculo(admin.TabularInline):
    model = Despacho
    fk_name = "vehiculo"
    extra = 0
    show_change_link = True
    fields = (
        "estado", "ruta", "carga", "aeronave", "conductor",
        "fecha_salida", "fecha_llegada_estimada",
    )
    autocomplete_fields = ("ruta", "carga", "conductor")

class DespachoInlineAeronave(admin.TabularInline):
    model = Despacho
    fk_name = "aeronave"
    extra = 0
    show_change_link = True
    fields = (
        "estado", "ruta", "carga", "piloto",
        "fecha_salida", "fecha_llegada_estimada",
    )
    autocomplete_fields = ("ruta", "carga", "piloto")

class DespachoInlineConductor(admin.TabularInline):
    model = Despacho
    fk_name = "conductor"
    extra = 0
    show_change_link = True
    fields = (
        "estado", "ruta", "carga", "vehiculo",
        "fecha_salida", "fecha_llegada_estimada",
    )
    autocomplete_fields = ("ruta", "carga", "vehiculo")

class DespachoInlinePiloto(admin.TabularInline):
    model = Despacho
    fk_name = "piloto"
    extra = 0
    show_change_link = True
    fields = (
        "estado", "ruta", "carga", "aeronave",
        "fecha_salida", "fecha_llegada_estimada",
    )
    autocomplete_fields = ("ruta", "carga", "aeronave")


# ================== Admins de modelos ==================
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ("id", "rut", "razon_social", "contacto", "email")
    search_fields = ("rut", "razon_social", "contacto", "email")
    ordering = ("razon_social",)
    list_per_page = 25
    save_on_top = True


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ("id", "patente", "marca", "modelo", "anio", "capacidad_kg")
    search_fields = ("patente", "marca", "modelo")
    list_filter = ("anio",)
    ordering = ("patente",)
    list_per_page = 25
    save_on_top = True
    inlines = [DespachoInlineVehiculo]


@admin.register(Aeronave)
class AeronaveAdmin(admin.ModelAdmin):
    list_display = ("id", "matricula", "fabricante", "modelo", "anio", "capacidad_kg")
    search_fields = ("matricula", "fabricante", "modelo")
    list_filter = ("anio",)
    ordering = ("matricula",)
    list_per_page = 25
    save_on_top = True
    inlines = [DespachoInlineAeronave]


@admin.register(Conductor)
class ConductorAdmin(admin.ModelAdmin):
    list_display = ("id", "rut", "nombre", "licencia_clase", "licencia_vigencia")
    search_fields = ("rut", "nombre", "licencia_clase")
    list_filter = ("licencia_clase", "licencia_vigencia")
    ordering = ("nombre",)
    list_per_page = 25
    save_on_top = True
    inlines = [DespachoInlineConductor]


@admin.register(Piloto)
class PilotoAdmin(admin.ModelAdmin):
    list_display = ("id", "rut", "nombre", "licencia_vigencia")
    search_fields = ("rut", "nombre")
    list_filter = ("licencia_vigencia",)
    ordering = ("nombre",)
    list_per_page = 25
    save_on_top = True
    inlines = [DespachoInlinePiloto]


@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ("id", "codigo", "tipo_transporte", "origen", "destino", "distancia_km", "duracion_estimada_h")
    search_fields = ("codigo", "origen", "destino")
    list_filter = ("tipo_transporte",)
    ordering = ("codigo",)
    list_per_page = 25
    save_on_top = True
    inlines = [DespachoInlineRuta]


@admin.register(Carga)
class CargaAdmin(admin.ModelAdmin):
    list_display = ("id", "descripcion", "tipo", "cliente", "peso_kg", "valor_declarado")
    search_fields = ("descripcion", "cliente__razon_social")
    list_filter = ("tipo", "cliente")
    ordering = ("-peso_kg",)
    list_per_page = 25
    save_on_top = True
    autocomplete_fields = ("cliente",)
    inlines = [DespachoInlineCarga]


@admin.register(Despacho)
class DespachoAdmin(admin.ModelAdmin):
    list_display = (
        "id", "estado", "ruta", "carga", "vehiculo", "aeronave", "conductor", "piloto",
        "fecha_salida", "fecha_llegada_estimada",
    )
    search_fields = ("ruta__codigo", "carga__descripcion")
    list_filter = ("estado", "ruta", "vehiculo", "aeronave", "conductor", "piloto")
    ordering = ("-fecha_salida",)
    date_hierarchy = "fecha_salida"
    list_per_page = 25
    save_on_top = True
    autocomplete_fields = ("ruta", "carga", "vehiculo", "aeronave", "conductor", "piloto")


# ================== Admin de Usuarios (creación/edición) ==================
class CustomUserAdmin(BaseUserAdmin):
    add_form = CustomUserCreationForm
    form = CustomUserChangeForm
    model = User

    list_display = (
        "id", "username", "email", "first_name", "last_name",
        "is_active", "is_staff", "is_superuser", "last_login", "date_joined"
    )
    list_filter = ("is_active", "is_staff", "is_superuser")
    ordering = ("username",)
    search_fields = ("username", "email", "first_name", "last_name")

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Información personal", {"fields": ("first_name", "last_name", "email")}),
        ("Permisos", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Fechas importantes", {"fields": ("last_login", "date_joined")}),
    )
    readonly_fields = ("last_login", "date_joined")

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "username", "email", "first_name", "last_name",
                "password1", "password2",
                "is_active", "is_staff", "is_superuser", "groups", "user_permissions"
            ),
        }),
    )

# Re-registrar User con nuestro admin custom
try:
    admin.site.unregister(User)
except admin.sites.NotRegistered:
    pass
admin.site.register(User, CustomUserAdmin)

# ================== Personalización del admin ==================
admin.site.site_header = "Logística – Administración"
admin.site.site_title = "Logística – Admin"
admin.site.index_title = "Panel de control"
admin.site.empty_value_display = "—"
