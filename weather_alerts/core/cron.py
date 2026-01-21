from .alerts import check_and_alert

def run():
    """
    This function is triggered by django-crontab.
    It checks weather conditions for monitored cities and sends alerts if needed.
    """
    check_and_alert()