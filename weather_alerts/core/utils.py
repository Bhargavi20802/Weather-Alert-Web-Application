import requests
from django.conf import settings
from .models import WeatherAlert
# Replace with your actual OpenWeatherMap API key
API_KEY = '862a79b2fb9cb952072f88190c4d63f6'

# 🌤 Get current weather by city name
def get_weather(city):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"Error fetching current weather: {e}")
    return None

# 📅 Get 7-day and hours forecast by city name
def get_forecast(city):
    api_key = settings.OPENWEATHER_API_KEY

    # Step 1: Get coordinates from city name
    geo_url = f'http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={api_key}'
    try:
        geo_response = requests.get(geo_url)
        if geo_response.status_code == 200 and geo_response.json():
            lat = geo_response.json()[0]['lat']
            lon = geo_response.json()[0]['lon']

            # Step 2: Get forecast using coordinates
            forecast_url = f'https://api.openweathermap.org/data/2.5/onecall?lat={lat}&lon={lon}&exclude=minutely,alerts&appid={api_key}&units=metric'
            forecast_response = requests.get(forecast_url)
            if forecast_response.status_code == 200:
                data = forecast_response.json()
                return {
                    'daily': data.get('daily', [])[:7],   # 7-day forecast
                    'hourly': data.get('hourly', [])[:24] # next 24 hours
                }
    except Exception as e:
        print(f"Error fetching forecast: {e}")
    return {'daily': [], 'hourly': []}

def get_weather_by_coords(lat, lon):
    """
    Fetch current weather using latitude and longitude.
    """
    api_key = settings.OPENWEATHER_API_KEY
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        if response.status_code == 200:
            return data
        else:
            print("Error from OpenWeather API:", data)
            return None
    except Exception as e:
        print("Error fetching weather by coordinates:", e)
        return None

def get_city_from_coords(lat, lon):
    api_key = settings.OPENWEATHER_API_KEY
    url = f"http://api.openweathermap.org/geo/1.0/reverse?lat={lat}&lon={lon}&limit=1&appid={api_key}"
    try:
        response = requests.get(url)
        if response.status_code == 200 and response.json():
             return response.json()[0]['name']
    except Exception as e:
        print(f"Error reverse geocoding: {e}")
    return None

def get_forecast_by_coords(lat, lon):
    api_key = settings.OPENWEATHER_API_KEY
    url = f"https://api.openweathermap.org/data/2.5/onecall?lat={lat}&lon={lon}&exclude=current,minutely,hourly,alerts&units=metric&appid={api_key}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return {
            'city': f"{lat},{lon}",
            'daily': data['daily'][:7]  # 7-day forecast
        }
    return None

def check_weather_alerts(city, weather_data):
    temp = weather_data['main']['temp']
    humidity = weather_data['main']['humidity']

    if temp > 40:
        WeatherAlert.objects.create(
            city=city,
            alert_type="Heat Alert",
            message=f"High temperature detected: {temp}°C"
        )

    if temp < 10:
        WeatherAlert.objects.create(
            city=city,
            alert_type="Cold Alert",
            message=f"Low temperature detected: {temp}°C"
        )

    if humidity > 85:
        WeatherAlert.objects.create(
            city=city,
            alert_type="Humidity Alert",
            message=f"High humidity level: {humidity}%"
        )