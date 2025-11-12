from django.db import models
from django.core.exceptions import ValidationError

class Cliente(models.Model):
    razon_social = models.CharField(max_length=120)
    rut = models.CharField(max_length=15, unique=True)
    contacto = models.CharField(max_length=120)
    email = models.EmailField()
    telefono = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return f"{self.razon_social} ({self.rut})"

class Carga(models.Model):
    TIPO_CHOICES = [
        ("GEN", "General"),
        ("PEL", "Peligrosa"),
        ("REF", "Refrigerada"),
    ]
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="cargas")
    descripcion = models.CharField(max_length=200)
    peso_kg = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(max_length=3, choices=TIPO_CHOICES, default="GEN")
    valor_declarado = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    seguro = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.descripcion} ({self.get_tipo_display()})"

class Vehiculo(models.Model):
    patente = models.CharField(max_length=12, unique=True)
    marca = models.CharField(max_length=60)
    modelo = models.CharField(max_length=60)
    anio = models.PositiveIntegerField()
    capacidad_kg = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.patente} - {self.marca} {self.modelo}"

class Aeronave(models.Model):
    matricula = models.CharField(max_length=12, unique=True)
    fabricante = models.CharField(max_length=60)
    modelo = models.CharField(max_length=60)
    anio = models.PositiveIntegerField()
    capacidad_kg = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.matricula} - {self.fabricante} {self.modelo}"

class Conductor(models.Model):
    rut = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=120)
    licencia_clase = models.CharField(max_length=10)
    licencia_vigencia = models.DateField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"

class Piloto(models.Model):
    rut = models.CharField(max_length=15, unique=True)
    nombre = models.CharField(max_length=120)
    certificaciones = models.TextField(blank=True)
    licencia_vigencia = models.DateField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} ({self.rut})"

class Ruta(models.Model):
    TIPO_TRANSPORTE = [
        ("TER", "Terrestre"),
        ("AER", "Aéreo"),
    ]
    codigo = models.CharField(max_length=20, unique=True)
    origen = models.CharField(max_length=120)
    destino = models.CharField(max_length=120)
    tipo_transporte = models.CharField(max_length=3, choices=TIPO_TRANSPORTE, default="TER")
    distancia_km = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    duracion_estimada_h = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.codigo}: {self.origen} → {self.destino} ({self.get_tipo_transporte_display()})"

class Despacho(models.Model):
    ESTADO_CHOICES = [
        ("PEN", "Pendiente"),
        ("RUTA", "En ruta"),
        ("ENT", "Entregado"),
    ]
    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT, related_name="despachos")
    vehiculo = models.ForeignKey(Vehiculo, null=True, blank=True, on_delete=models.PROTECT)
    aeronave = models.ForeignKey(Aeronave, null=True, blank=True, on_delete=models.PROTECT)
    conductor = models.ForeignKey(Conductor, null=True, blank=True, on_delete=models.PROTECT)
    piloto = models.ForeignKey(Piloto, null=True, blank=True, on_delete=models.PROTECT)
    carga = models.ForeignKey(Carga, on_delete=models.PROTECT, related_name="despachos")

    fecha_salida = models.DateTimeField()
    fecha_llegada_estimada = models.DateTimeField(null=True, blank=True)
    estado = models.CharField(max_length=4, choices=ESTADO_CHOICES, default="PEN")
    observaciones = models.TextField(blank=True)

    def clean(self):
        # Valida coherencia vehículo/aeronave segun tipo de ruta
        if self.ruta and self.ruta.tipo_transporte == "TER":
            if not self.vehiculo or not self.conductor:
                raise ValidationError("Rutas TER requieren vehiculo y conductor.")
            if self.aeronave or self.piloto:
                raise ValidationError("Rutas TER no deben tener aeronave/piloto.")
        if self.ruta and self.ruta.tipo_transporte == "AER":
            if not self.aeronave or not self.piloto:
                raise ValidationError("Rutas AER requieren aeronave y piloto.")
            if self.vehiculo or self.conductor:
                raise ValidationError("Rutas AER no deben tener vehiculo/conductor.")

    def __str__(self):
        return f"Despacho #{self.id} - {self.ruta.codigo} [{self.get_estado_display()}]"