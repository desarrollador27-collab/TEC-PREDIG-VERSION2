import django
from django.conf import settings
from django.core.wsgi import get_wsgi_application

django.setup()

try:
	from archivematica.search import client
except ImportError:
	client = None

application = get_wsgi_application()

# Set up Elasticsearch client
if client is not None:
	client.setup_reading_from_conf(settings)
