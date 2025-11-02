import os
from django.core.wsgi import get_wsgi_application

# Set the default settings module for the 'render' deployment or local
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'suicide_detection_project.settings')

# Get WSGI application for serving the project
application = get_wsgi_application()



