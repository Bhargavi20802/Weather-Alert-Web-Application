from .utils import get_weather
from .models import WeatherLog
from django.core.mail import send_mail
from django.utils import timezone

# List of cities to monitor
MONITORED_CITIES = ['Delhi', 'Mumbai', 'Chennai', 'Kolkata', 'Bangalore', 'Hyderabad', 'Ahmedabad']

# Thresholds
TEMP_ALERT_THRESHOLD = 40  # Celsius
RAIN_KEYWORDS = ['Rain', 'Thunderstorm', 'Drizzle']

# Email recipients (can be dynamic or user-based)
ALERT_RECIPIENTS = ['user@example.com']  # Replace with actual user emails

def check_and_alert():
    for city in MONITORED_CITIES:
        data = get_weather(city)
        if data:
            temp = data['main']['temp']
            condition = data['weather'][0]['main']
            humidity = data['main']['humidity']

            should_alert = temp >= TEMP_ALERT_THRESHOLD or condition in RAIN_KEYWORDS

            if should_alert:
                # Send email alert
                subject = f"⚠️ Weather Alert for {city}"
                message = f"Condition: {condition}\nTemperature: {temp}°C\nHumidity: {humidity}%\nStay safe and take precautions."
                send_mail(
                    subject=subject,
                    message=message,
                    from_email='weather-alerts@yourdomain.com',
                    recipient_list=ALERT_RECIPIENTS,
                    fail_silently=True,
                )

                # Log the alert
                WeatherLog.objects.create(
                    city=weather['city'],
                    temperature=weather['temp'],
                    condition=weather['condition'],
                    humidity=weather['humidity'],
                    alert_sent=weather['temperature'] > 40 
                )
            else:
                # Log without alert
                WeatherLog.objects.create(
                    city=city,
                    temperature=temp,
                    condition=condition,
                    humidity=humidity,
                    alert_sent=False
                )