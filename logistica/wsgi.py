import os
from django.core.wsgi import get_wsgi_application

# 👇 Apunta al paquete correcto
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "logistica.settings")

application = get_wsgi_application()
