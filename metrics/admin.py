from django.contrib import admin
from .models import Station, Metric

@admin.register(Station)
class StationAdmin(admin.ModelAdmin):
    list_display = ('name', 'ip_address', 'station_type', 'created_at')
    list_filter = ('station_type',)
    search_fields = ('name', 'ip_address')

@admin.register(Metric)
class MetricAdmin(admin.ModelAdmin):
    list_display = ('station', 'cpu', 'ram', 'traffic', 'timestamp', 'weight')
    list_filter = ('station', 'weight')
    search_fields = ('station__name',)
    ordering = ('-timestamp',)