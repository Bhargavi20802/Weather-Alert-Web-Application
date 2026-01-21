from django.db import models

class WeatherLog(models.Model):
    city = models.CharField(max_length=100)
    temperature = models.FloatField()
    condition = models.CharField(max_length=100)
    humidity = models.IntegerField()
    alert_sent = models.BooleanField(default=False)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - {self.temperature}°C - {self.condition} ({self.timestamp.strftime('%Y-%m-%d %H:%M')})"


class WeatherAlert(models.Model):
    city = models.CharField(max_length=100)
    alert_type = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - {self.alert_type}"
