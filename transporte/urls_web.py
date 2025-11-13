# transporte/urls_web.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views_web as vw

urlpatterns = [
    # Home & Panel
    path("", vw.HomeView.as_view(), name="home"),
    path("panel/", vw.PanelView.as_view(), name="panel"),

    # Sesión (usa tus templates transporte/login.html y transporte/logout.html)
    path("login/",  auth_views.LoginView.as_view(template_name="transporte/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
    # Clientes
    path("clientes/",                 vw.ClienteList.as_view(),   name="cliente_list"),
    path("clientes/nuevo/",           vw.ClienteCreate.as_view(), name="cliente_create"),
    path("clientes/<int:pk>/editar/", vw.ClienteUpdate.as_view(), name="cliente_update"),
    path("clientes/<int:pk>/eliminar/", vw.ClienteDelete.as_view(), name="cliente_delete"),

    # Vehículos
    path("vehiculos/",                 vw.VehiculoList.as_view(),   name="vehiculo_list"),
    path("vehiculos/nuevo/",           vw.VehiculoCreate.as_view(), name="vehiculo_create"),
    path("vehiculos/<int:pk>/editar/", vw.VehiculoUpdate.as_view(), name="vehiculo_update"),
    path("vehiculos/<int:pk>/eliminar/", vw.VehiculoDelete.as_view(), name="vehiculo_delete"),

    # Aeronaves
    path("aeronaves/",                 vw.AeronaveList.as_view(),   name="aeronave_list"),
    path("aeronaves/nuevo/",           vw.AeronaveCreate.as_view(), name="aeronave_create"),
    path("aeronaves/<int:pk>/editar/", vw.AeronaveUpdate.as_view(), name="aeronave_update"),
    path("aeronaves/<int:pk>/eliminar/", vw.AeronaveDelete.as_view(), name="aeronave_delete"),

    # Conductores
    path("conductores/",                 vw.ConductorList.as_view(),   name="conductor_list"),
    path("conductores/nuevo/",           vw.ConductorCreate.as_view(), name="conductor_create"),
    path("conductores/<int:pk>/editar/", vw.ConductorUpdate.as_view(), name="conductor_update"),
    path("conductores/<int:pk>/eliminar/", vw.ConductorDelete.as_view(), name="conductor_delete"),

    # Pilotos
    path("pilotos/",                 vw.PilotoList.as_view(),   name="piloto_list"),
    path("pilotos/nuevo/",           vw.PilotoCreate.as_view(), name="piloto_create"),
    path("pilotos/<int:pk>/editar/", vw.PilotoUpdate.as_view(), name="piloto_update"),
    path("pilotos/<int:pk>/eliminar/", vw.PilotoDelete.as_view(), name="piloto_delete"),

    # Rutas
    path("rutas/",                 vw.RutaList.as_view(),   name="ruta_list"),
    path("rutas/nuevo/",           vw.RutaCreate.as_view(), name="ruta_create"),
    path("rutas/<int:pk>/editar/", vw.RutaUpdate.as_view(), name="ruta_update"),
    path("rutas/<int:pk>/eliminar/", vw.RutaDelete.as_view(), name="ruta_delete"),

    # Cargas
    path("cargas/",                 vw.CargaList.as_view(),   name="carga_list"),
    path("cargas/nuevo/",           vw.CargaCreate.as_view(), name="carga_create"),
    path("cargas/<int:pk>/editar/", vw.CargaUpdate.as_view(), name="carga_update"),
    path("cargas/<int:pk>/eliminar/", vw.CargaDelete.as_view(), name="carga_delete"),

    # Despachos
    path("despachos/",                 vw.DespachoList.as_view(),   name="despacho_list"),
    path("despachos/nuevo/",           vw.DespachoCreate.as_view(), name="despacho_create"),
    path("despachos/<int:pk>/editar/", vw.DespachoUpdate.as_view(), name="despacho_update"),
    path("despachos/<int:pk>/eliminar/", vw.DespachoDelete.as_view(), name="despacho_delete"),

    # Usuarios (solo staff; ya controlado en las vistas)
    path("usuarios/",                    vw.UserList.as_view(),   name="user_list"),
    path("usuarios/nuevo/",              vw.UserCreate.as_view(), name="user_create"),
    path("usuarios/<int:pk>/editar/",    vw.UserUpdate.as_view(), name="user_update"),
    path("usuarios/<int:pk>/eliminar/",  vw.UserDelete.as_view(), name="user_delete"),
]
