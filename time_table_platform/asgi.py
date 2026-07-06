import os

from django.core.asgi import get_asgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "time_table_platform.settings")

application = get_asgi_application()
