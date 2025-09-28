from .models import RegistryProvince, RegistryRegion, QueryDateRegistry

from django.contrib import admin

# Register your models here.

admin.site.register(RegistryProvince)
admin.site.register(RegistryRegion)
admin.site.register(QueryDateRegistry)