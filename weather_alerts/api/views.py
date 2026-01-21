from rest_framework import generics
from core.models import WeatherLog
from .serializers import WeatherLogSerializer
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

# 🔍 List all weather logs (with optional filtering)
class WeatherLogListCreateView(generics.ListCreateAPIView):
    queryset = WeatherLog.objects.all().order_by('-timestamp')
    serializer_class = WeatherLogSerializer
    filter_backends = [SearchFilter, DjangoFilterBackend]
    search_fields = ['city', 'condition']
    filterset_fields = ['city', 'alert_sent']

# 📣 List only alerts
class WeatherAlertListView(generics.ListAPIView):
    queryset = WeatherLog.objects.filter(alert_sent=True).order_by('-timestamp')
    serializer_class = WeatherLogSerializer
    filter_backends = [SearchFilter, DjangoFilterBackend]
    search_fields = ['city', 'condition']
    filterset_fields = ['city']