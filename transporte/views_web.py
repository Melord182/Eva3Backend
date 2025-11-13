# transporte/views_web.py
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth import get_user_model
from django.shortcuts import redirect

from .forms import CustomUserCreationForm, CustomUserChangeForm
from .models import (
    Cliente, Carga, Vehiculo, Aeronave,
    Conductor, Piloto, Ruta, Despacho
)

# =======================
# Home: si estás logueado, manda al panel
# =======================
class HomeView(TemplateView):
    template_name = "transporte/home.html"

    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("panel")
        return super().get(request, *args, **kwargs)

# =======================
# Panel con contadores
# =======================
class PanelView(LoginRequiredMixin, TemplateView):
    template_name = "transporte/panel.html"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx.update({
            "count_clientes":  Cliente.objects.count(),
            "count_cargas":    Carga.objects.count(),
            "count_rutas":     Ruta.objects.count(),
            "count_despachos": Despacho.objects.count(),
            "count_vehiculos": Vehiculo.objects.count(),
            "count_aeronaves": Aeronave.objects.count(),
        })
        return ctx

# =======================
# Base para listados con paginación
# =======================
class BaseListView(LoginRequiredMixin, ListView):
    paginate_by = 10

# =======================
# Clientes
# =======================
class ClienteList(BaseListView):
    model = Cliente
    template_name = "transporte/cliente_list.html"

class ClienteCreate(LoginRequiredMixin, CreateView):
    model = Cliente
    fields = "__all__"
    template_name = "transporte/cliente_form.html"
    success_url = reverse_lazy("cliente_list")

class ClienteUpdate(LoginRequiredMixin, UpdateView):
    model = Cliente
    fields = "__all__"
    template_name = "transporte/cliente_form.html"
    success_url = reverse_lazy("cliente_list")

class ClienteDelete(LoginRequiredMixin, DeleteView):
    model = Cliente
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("cliente_list")

# =======================
# Vehículos
# =======================
class VehiculoList(BaseListView):
    model = Vehiculo
    template_name = "transporte/vehiculo_list.html"

class VehiculoCreate(LoginRequiredMixin, CreateView):
    model = Vehiculo
    fields = "__all__"
    template_name = "transporte/vehiculo_form.html"
    success_url = reverse_lazy("vehiculo_list")

class VehiculoUpdate(LoginRequiredMixin, UpdateView):
    model = Vehiculo
    fields = "__all__"
    template_name = "transporte/vehiculo_form.html"
    success_url = reverse_lazy("vehiculo_list")

class VehiculoDelete(LoginRequiredMixin, DeleteView):
    model = Vehiculo
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("vehiculo_list")

# =======================
# Aeronaves
# =======================
class AeronaveList(BaseListView):
    model = Aeronave
    template_name = "transporte/aeronave_list.html"

class AeronaveCreate(LoginRequiredMixin, CreateView):
    model = Aeronave
    fields = "__all__"
    template_name = "transporte/aeronave_form.html"
    success_url = reverse_lazy("aeronave_list")

class AeronaveUpdate(LoginRequiredMixin, UpdateView):
    model = Aeronave
    fields = "__all__"
    template_name = "transporte/aeronave_form.html"
    success_url = reverse_lazy("aeronave_list")

class AeronaveDelete(LoginRequiredMixin, DeleteView):
    model = Aeronave
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("aeronave_list")

# =======================
# Conductores
# =======================
class ConductorList(BaseListView):
    model = Conductor
    template_name = "transporte/conductor_list.html"

class ConductorCreate(LoginRequiredMixin, CreateView):
    model = Conductor
    fields = "__all__"
    template_name = "transporte/conductor_form.html"
    success_url = reverse_lazy("conductor_list")

class ConductorUpdate(LoginRequiredMixin, UpdateView):
    model = Conductor
    fields = "__all__"
    template_name = "transporte/conductor_form.html"
    success_url = reverse_lazy("conductor_list")

class ConductorDelete(LoginRequiredMixin, DeleteView):
    model = Conductor
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("conductor_list")

# =======================
# Pilotos
# =======================
class PilotoList(BaseListView):
    model = Piloto
    template_name = "transporte/piloto_list.html"

class PilotoCreate(LoginRequiredMixin, CreateView):
    model = Piloto
    fields = "__all__"
    template_name = "transporte/piloto_form.html"
    success_url = reverse_lazy("piloto_list")

class PilotoUpdate(LoginRequiredMixin, UpdateView):
    model = Piloto
    fields = "__all__"
    template_name = "transporte/piloto_form.html"
    success_url = reverse_lazy("piloto_list")

class PilotoDelete(LoginRequiredMixin, DeleteView):
    model = Piloto
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("piloto_list")

# =======================
# Rutas
# =======================
class RutaList(BaseListView):
    model = Ruta
    template_name = "transporte/ruta_list.html"

class RutaCreate(LoginRequiredMixin, CreateView):
    model = Ruta
    fields = "__all__"
    template_name = "transporte/ruta_form.html"
    success_url = reverse_lazy("ruta_list")

class RutaUpdate(LoginRequiredMixin, UpdateView):
    model = Ruta
    fields = "__all__"
    template_name = "transporte/ruta_form.html"
    success_url = reverse_lazy("ruta_list")

class RutaDelete(LoginRequiredMixin, DeleteView):
    model = Ruta
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("ruta_list")

# =======================
# Cargas
# =======================
class CargaList(BaseListView):
    model = Carga
    template_name = "transporte/carga_list.html"

class CargaCreate(LoginRequiredMixin, CreateView):
    model = Carga
    fields = "__all__"
    template_name = "transporte/carga_form.html"
    success_url = reverse_lazy("carga_list")

class CargaUpdate(LoginRequiredMixin, UpdateView):
    model = Carga
    fields = "__all__"
    template_name = "transporte/carga_form.html"
    success_url = reverse_lazy("carga_list")

class CargaDelete(LoginRequiredMixin, DeleteView):
    model = Carga
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("carga_list")

# =======================
# Despachos
# =======================
class DespachoList(BaseListView):
    model = Despacho
    template_name = "transporte/despacho_list.html"

class DespachoCreate(LoginRequiredMixin, CreateView):
    model = Despacho
    fields = "__all__"
    template_name = "transporte/despacho_form.html"
    success_url = reverse_lazy("despacho_list")

class DespachoUpdate(LoginRequiredMixin, UpdateView):
    model = Despacho
    fields = "__all__"
    template_name = "transporte/despacho_form.html"
    success_url = reverse_lazy("despacho_list")

class DespachoDelete(LoginRequiredMixin, DeleteView):
    model = Despacho
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("despacho_list")

# =======================
# Gestión de Usuarios (solo staff/superuser)
# =======================
User = get_user_model()

class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser

class UserList(LoginRequiredMixin, StaffRequiredMixin, ListView):
    model = User
    template_name = "transporte/user_list.html"
    context_object_name = "users"
    paginate_by = 10
    ordering = ["username"]

class UserCreate(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = User
    form_class = CustomUserCreationForm
    template_name = "transporte/user_form.html"
    success_url = reverse_lazy("user_list")

class UserUpdate(LoginRequiredMixin, StaffRequiredMixin, UpdateView):
    model = User
    form_class = CustomUserChangeForm
    template_name = "transporte/user_form.html"
    success_url = reverse_lazy("user_list")

class UserDelete(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = User
    template_name = "transporte/confirm_delete.html"
    success_url = reverse_lazy("user_list")
