# mi_proyecto/context_processors.py
from django.conf import settings

def google_analytics(request):
    return {
        'GOOGLE_ANALYTICS_MEASUREMENT_ID': settings.GOOGLE_ANALYTICS_MEASUREMENT_ID,
        'GOOGLE_ANALYTICS_STREAM_ID': settings.GOOGLE_ANALYTICS_STREAM_ID,
        'GOOGLE_ANALYTICS_PROPERTY_ID': settings.GOOGLE_ANALYTICS_PROPERTY_ID,
    }