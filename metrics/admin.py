from django.contrib import admin
from .models import Station

@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    list_display = ('name', 'ip_address', 'station_type', 'created_at')
    list_filter = ('station_type',)
    search_fields = ('name', 'ip_address')