from django.urls import path
from .views import (
    weather_page,
    weather_api,
    forecast_page,
    alerts_page,
    dashboard_page,
    about_page,
)

urlpatterns = [
    # 🌤 Home page for current weather
    path('', weather_page, name='weather'),

    # 📡 API endpoint for mobile or frontend apps
    path('api/weather/', weather_api, name='weather_api'),

    # 📅 7-day forecast page
    path('forecast/', forecast_page, name='forecast'),

    # 📣 Alerts and notifications page
    path('alerts/', alerts_page, name='alerts'),

    # 📊 Admin dashboard page
    path('dashboard/', dashboard_page, name='dashboard'),

    # ℹ️ About page
    path('about/', about_page, name='about'),
]