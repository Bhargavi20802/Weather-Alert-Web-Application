from django.urls import path
from .views import WeatherLogListCreateView, WeatherAlertListView

urlpatterns = [
    path('logs/', WeatherLogListCreateView.as_view(), name='weather_logs'),
    path('alerts/', WeatherAlertListView.as_view(), name='weather_alerts'),
]