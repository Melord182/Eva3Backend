# transporte/management/commands/seed_data.py
from django.core.management.base import BaseCommand
from django.db import transaction
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.db.models import DateTimeField, DateField
from datetime import date, datetime, timedelta

from transporte.models import (
    Cliente, Carga, Vehiculo, Aeronave,
    Conductor, Piloto, Ruta, Despacho
)


def _coerce_for_field(model_cls, field_name, when_dt, tz):
    """
    Adapta 'when_dt' al tipo real del campo:
    - DateTimeField -> datetime aware
    - DateField     -> date
    """
    field = model_cls._meta.get_field(field_name)
    if isinstance(field, DateTimeField):
        if when_dt is None:
            return None
        return when_dt if tz.is_aware(when_dt) else tz.make_aware(when_dt)
    if isinstance(field, DateField):
        if when_dt is None:
            return None
        if isinstance(when_dt, datetime):
            return when_dt.date()
        return when_dt
    return when_dt


class Command(BaseCommand):
    help = "Crea datos de prueba (seed) para la app 'transporte'. Idempotente."

    # ---------- Utilidades ----------
    def _choice_pick(self, model_cls, field_name, prefer_keywords):
        """
        Devuelve un valor válido para un campo con choices buscando por palabras clave.
        Si no matchea, retorna el primer valor de choices. Si no hay choices, retorna None.
        """
        try:
            field = model_cls._meta.get_field(field_name)
        except Exception:
            return None

        choices = getattr(field, "choices", None)
        if not choices:
            return None

        keys = [k.lower() for k in prefer_keywords]
        for val, label in choices:
            v = str(val).lower()
            l = str(label).lower()
            if any(k in v or k in l for k in keys):
                return val

        return choices[0][0]  # fallback

    # ---------- Seed ----------
    @transaction.atomic
    def handle(self, *args, **options):
        User = get_user_model()

        # 1) Superusuario
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser(
                username="admin",
                email="admin@example.com",
                password="admin1234",
            )
            self.stdout.write(self.style.SUCCESS("✔ Superusuario admin/admin1234 creado"))
        else:
            self.stdout.write("ℹ Superusuario 'admin' ya existe")

        # 2) Clientes
        clientes_data = [
            dict(rut="76.543.210-1", razon_social="Frutales Patagonia Ltda.", contacto="María Oyarzún",
                 email="maria@frutalespatagonia.cl", telefono="+56 9 1234 5678"),
            dict(rut="96.111.222-3", razon_social="AgroAndes SpA", contacto="Pedro Muñoz",
                 email="pedro@agroandes.cl", telefono="+56 2 2555 1111"),
            dict(rut="65.555.333-9", razon_social="Exportadora del Sur S.A.", contacto="Bárbara Ríos",
                 email="barbara@exportsur.cl", telefono="+56 9 8765 4321"),
        ]
        clientes = []
        for c in clientes_data:
            obj, _ = Cliente.objects.get_or_create(rut=c["rut"], defaults=c)
            clientes.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Clientes: {len(clientes)}"))

        # 3) Vehículos
        vehiculos_data = [
            dict(patente="KJTL11", marca="Mercedes-Benz", modelo="Actros 2545", anio=2020, capacidad_kg=26000),
            dict(patente="PRFG77", marca="Volvo",        modelo="FH 500",      anio=2019, capacidad_kg=25000),
            dict(patente="XTBP92", marca="Scania",       modelo="R450",        anio=2021, capacidad_kg=28000),
        ]
        vehiculos = []
        for v in vehiculos_data:
            obj, _ = Vehiculo.objects.get_or_create(patente=v["patente"], defaults=v)
            vehiculos.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Vehículos: {len(vehiculos)}"))

        # 4) Aeronaves
        aeronaves_data = [
            dict(matricula="CC-ABC", fabricante="Cessna",  modelo="208B Grand Caravan", anio=2018, capacidad_kg=1400),
            dict(matricula="CC-XYZ", fabricante="Pilatus", modelo="PC-12 NG",            anio=2020, capacidad_kg=1200),
        ]
        aeronaves = []
        for a in aeronaves_data:
            obj, _ = Aeronave.objects.get_or_create(matricula=a["matricula"], defaults=a)
            aeronaves.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Aeronaves: {len(aeronaves)}"))

        # 5) Conductores
        conductores_data = [
            dict(rut="13.456.789-0", nombre="Juan Tabilo",   licencia_clase="A5",
                 licencia_vigencia=date.today() + timedelta(days=365*2), activo=True),
            dict(rut="17.222.333-4", nombre="Carla Verdugo", licencia_clase="A4",
                 licencia_vigencia=date.today() + timedelta(days=365*1), activo=True),
        ]
        conductores = []
        for d in conductores_data:
            obj, _ = Conductor.objects.get_or_create(rut=d["rut"], defaults=d)
            conductores.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Conductores: {len(conductores)}"))

        # 6) Pilotos
        pilotos_data = [
            dict(rut="18.765.432-1", nombre="Rodrigo Mella",
                 licencia_vigencia=date.today() + timedelta(days=365*3), activo=True),
            dict(rut="12.345.678-5", nombre="Valentina Solar",
                 licencia_vigencia=date.today() + timedelta(days=365*4), activo=True),
        ]
        pilotos = []
        for p in pilotos_data:
            obj, _ = Piloto.objects.get_or_create(rut=p["rut"], defaults=p)
            pilotos.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Pilotos: {len(pilotos)}"))

        # 7) Rutas (detecta choices automáticamente)
        val_terrestre = self._choice_pick(Ruta, "tipo_transporte", ["terrestre", "tierra", "road", "camion"])
        val_aerea     = self._choice_pick(Ruta, "tipo_transporte", ["aérea", "aerea", "air", "avion"])

        rutas_data = [
            dict(codigo="RT-001", origen="Temuco",   destino="Puerto Montt", tipo_transporte=val_terrestre,
                 distancia_km=345, duracion_estimada_h=6.5),
            dict(codigo="RT-100", origen="Santiago", destino="La Serena",    tipo_transporte=val_terrestre,
                 distancia_km=470, duracion_estimada_h=7.0),
            dict(codigo="AR-777", origen="Santiago", destino="Concepción",   tipo_transporte=val_aerea,
                 distancia_km=430, duracion_estimada_h=1.0),
        ]
        rutas = []
        for r in rutas_data:
            obj, _ = Ruta.objects.get_or_create(codigo=r["codigo"], defaults=r)
            rutas.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Rutas: {len(rutas)}"))

        # 8) Cargas (detecta choices de tipo)
        val_fragil  = self._choice_pick(Carga, "tipo", ["frágil", "fragil", "delicada"])
        val_granel  = self._choice_pick(Carga, "tipo", ["granel", "granos", "bulk"])
        val_refrig  = self._choice_pick(Carga, "tipo", ["refrigerada", "frio", "refrigerado"])

        cargas_data = [
            dict(cliente=clientes[0], descripcion="Manzanas Fuji caja 18kg", peso_kg=2000, tipo=val_refrig,
                 valor_declarado=3_500_000, seguro=True),
            dict(cliente=clientes[1], descripcion="Harina a granel",          peso_kg=8000, tipo=val_granel,
                 valor_declarado=2_000_000, seguro=False),
            dict(cliente=clientes[2], descripcion="Vidrio templado 10mm",     peso_kg=1200, tipo=val_fragil,
                 valor_declarado=4_200_000, seguro=True),
        ]
        cargas = []
        for c in cargas_data:
            obj, _ = Carga.objects.get_or_create(
                cliente=c["cliente"],
                descripcion=c["descripcion"],
                defaults=c
            )
            cargas.append(obj)
        self.stdout.write(self.style.SUCCESS(f"✔ Cargas: {len(cargas)}"))

        # 9) Despachos (choices + fechas con respeto a tipos Date/DateTime)
        val_pendiente  = self._choice_pick(Despacho, "estado", ["pend", "pendiente", "por salir", "por_salida"]) or "PEND"
        val_transito   = self._choice_pick(Despacho, "estado", ["transit", "tránsito", "en_transito", "en tránsito"]) or "TRANS"
        val_entregado  = self._choice_pick(Despacho, "estado", ["entreg", "complet", "final"]) or "ENT"

        tz = timezone
        ANCLA = datetime(2025, 1, 10, 9, 0, 0)  # fecha ancla para idempotencia

        def _crear_despacho(ruta, medio, carga, estado, salida_dt, eta_dt, tz):
            """
            Crea (o reutiliza) un Despacho con lookup por:
            (ruta, carga, estado, fecha_salida).

            Incluye 'fecha_llegada_estimada' y los FKs del medio en defaults para
            no violar NOT NULL durante el INSERT si tu modelo los exige.
            """
            field_names = {f.name for f in Despacho._meta.get_fields()}

            salida_val = _coerce_for_field(Despacho, "fecha_salida", salida_dt, tz)
            eta_val    = _coerce_for_field(Despacho, "fecha_llegada_estimada", eta_dt, tz)

            # LOOKUP: incluye carga si el modelo la tiene (y en tu caso es NOT NULL)
            lookup = {
                "ruta": ruta,
                "estado": estado,
                "fecha_salida": salida_val,
            }
            if "carga" in field_names and carga is not None:
                lookup["carga"] = carga

            # DEFAULTS: ETA y FKs del medio
            defaults = {"fecha_llegada_estimada": eta_val}

            if medio == "terrestre":
                if "vehiculo" in field_names:
                    defaults["vehiculo"] = Vehiculo.objects.first()
                if "conductor" in field_names:
                    defaults["conductor"] = Conductor.objects.first()
                # por si tu modelo exige explicitamente None en opuestos (normalmente son nullables)
                if "aeronave" in field_names:
                    defaults["aeronave"] = None
                if "piloto" in field_names:
                    defaults["piloto"] = None
            else:
                if "aeronave" in field_names:
                    defaults["aeronave"] = Aeronave.objects.first()
                if "piloto" in field_names:
                    defaults["piloto"] = Piloto.objects.first()
                if "vehiculo" in field_names:
                    defaults["vehiculo"] = None
                if "conductor" in field_names:
                    defaults["conductor"] = None

            d, created = Despacho.objects.get_or_create(**lookup, defaults=defaults)

            # Si ya existía, sincronizamos por si cambió ETA o medios
            changed = False
            if hasattr(d, "fecha_llegada_estimada") and d.fecha_llegada_estimada != defaults["fecha_llegada_estimada"]:
                d.fecha_llegada_estimada = defaults["fecha_llegada_estimada"]; changed = True

            for k in ("vehiculo", "conductor", "aeronave", "piloto"):
                if k in defaults and hasattr(d, k):
                    if getattr(d, k) != defaults[k]:
                        setattr(d, k, defaults[k]); changed = True

            # Si el modelo tiene FK 'carga' y no estaba en lookup (caso raro), setéalo
            if "carga" in field_names and getattr(d, "carga", None) is None and carga is not None:
                d.carga = carga; changed = True

            if changed:
                d.save()
            return d

        despachos = []
        despachos.append(
            _crear_despacho(
                rutas[0], "terrestre", cargas[0], val_transito,
                salida_dt=ANCLA,
                eta_dt=ANCLA + timedelta(hours=8),
                tz=tz,
            )
        )
        despachos.append(
            _crear_despacho(
                rutas[1], "terrestre", cargas[1], val_pendiente,
                salida_dt=ANCLA + timedelta(days=1, hours=12),
                eta_dt=ANCLA + timedelta(days=2),
                tz=tz,
            )
        )
        despachos.append(
            _crear_despacho(
                rutas[2], "aereo", cargas[2], val_entregado,
                salida_dt=ANCLA - timedelta(days=1),
                eta_dt=(ANCLA - timedelta(days=1)) + timedelta(hours=4),
                tz=tz,
            )
        )

        self.stdout.write(self.style.SUCCESS(f"✔ Despachos: {len(despachos)}"))
        self.stdout.write(self.style.SUCCESS("✅ Seed completado con éxito"))
