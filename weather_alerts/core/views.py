from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import WeatherLog, WeatherAlert
from django.utils import timezone
from django.conf import settings
from .utils import get_weather, get_forecast, get_weather_by_coords, get_city_from_coords, check_weather_alerts
import requests

# 🌤 HTML view for current weather
def weather_page(request):
    city = request.GET.get('city')
    lat = request.GET.get('lat')
    lon = request.GET.get('lon')
    weather = None
    data = None
    alert = None
    

    if city:
        data = get_weather(city)
    elif lat and lon:
        data = get_weather_by_coords(lat, lon)  # You’ll need to define this in utils.py
        city = get_city_from_coords(lat, lon)

    if data:
        weather = {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'condition': data['weather'][0]['main'],
            'humidity': data['main']['humidity'],
            'icon': data['weather'][0]['icon'],
        }
        WeatherLog.objects.create(
            city=weather['city'],
            temperature=weather['temperature'],
            condition=weather['condition'],
            humidity=weather['humidity']
        )
    if data:
        temp = data['main']['temp']
        condition = data['weather'][0]['main']
        humidity = data['main']['humidity']
        # 🌡️ Trigger alert if temperature is extreme
        if temp > 40:
            alert = f" 🔥 Heat Alert: {temp}°C in {city}! "
        elif temp < 5:
            alert = f" ❄️ Cold Alert: {temp}°C in {city}! "
        weather ={
            'city' : city,
            'temperature' : temp,
            'condition' : condition,
            'humidity' : humidity,
            'icon' : data['weather'][0]['icon'],
            'alert' : alert
        }
        WeatherLog.objects.create(
            city=city,
            temperature=temp,
            condition=condition,
            humidity=humidity,
            alert_sent=bool(alert)
        )
    return render(request, 'core/home.html', {'weather': weather})

# 📡 API endpoint for weather data
@api_view(['GET'])
def weather_api(request):
    city = request.GET.get('city', 'Delhi')
    data = get_weather(city)
    if data:
        temp = data['main']['temp']
        condition = data['weather'][0]['main']
        humidity = data['main']['humidity']
        WeatherLog.objects.create(city=city, temperature=temp, condition=condition, humidity=humidity)
        return Response({'city': city, 'temperature': temp, 'condition': condition, 'humidity': humidity})
    return Response({'error': 'City not found'}, status=404)

# 📅 HTML view for 7-day forecast
def forecast_page(request):
    city = request.GET.get('city', 'Hyderabad')

    url = (
        f"https://api.openweathermap.org/data/2.5/forecast?"
        f"q={city}&appid={settings.OPENWEATHER_API_KEY}&units=metric"
    )

    daily = []
    hourly = []

    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            hourly = data.get('list', []) [:12]
    except Exception as e:
        print("API Error:", e)

    return render(request, 'core/forecast.html', {
        'forecast': daily,
        'hourly': hourly,
        'city': city
    })


# 📣 HTML view for recent alerts
def alerts_page(request):
    alerts = WeatherAlert.objects.order_by('-created_at')
    return render(request, 'core/alerts.html', {'alerts': alerts})

# 📊 Admin dashboard view
def dashboard_page(request):
    logs = WeatherLog.objects.all()
    alert_logs = logs.filter(alert_sent=True)  # 👈 Filter here
    unique_cities_count=logs.values_list('city',flat=True).distinct().count()

    log_data = list(logs.values('city', 'temperature', 'humidity', 'timestamp', 'alert_sent'))


    return render(request, 'core/dashboard.html', {
        'logs': logs,
        'alert_logs': alert_logs,
        'unique_cities_count':unique_cities_count,
        'log_data':log_data
    })


# ℹ️ About page
def about_page(request):
    return render(request, 'core/about.html')

api_key = settings.OPENWEATHER_API_KEY    