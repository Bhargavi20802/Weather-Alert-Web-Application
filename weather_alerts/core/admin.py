from django.contrib import admin
from .models import WeatherLog

@admin.register(WeatherLog)
class WeatherLogAdmin(admin.ModelAdmin):
    list_display = ('city', 'temperature', 'condition', 'humidity', 'alert_sent', 'timestamp')
    list_filter = ('city', 'condition', 'alert_sent')
    search_fields = ('city', 'condition')
    ordering = ('-timestamp',)
    readonly_fields = ('timestamp',)

    fieldsets = (
        (None, {
            'fields': ('city', 'temperature', 'condition', 'alert_sent', 'timestamp')
        }),
    )
