from rest_framework import serializers
from core.models import WeatherLog

class WeatherLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeatherLog
        fields = [
            'id',
            'city',
            'temperature',
            'condition',
            'humidity',
            'alert_sent',
            'timestamp'
        ]