import os
from django.core.asgi import get_asgi_application

# 👇 Apunta al paquete correcto
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "logistica.settings")

application = get_asgi_application()
