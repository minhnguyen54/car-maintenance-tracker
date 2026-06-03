from django.contrib import admin
from .models import MaintenanceLog

admin.site.register(MaintenanceLog)
admin.site.site_url = "/dashboard/"
