from rest_framework import serializers
from django.utils import timezone

class StatusSerializer(serializers.Serializer):
    status = serializers.CharField(max_length=100)
    date = serializers.DateTimeField()

class ErrorReportSerializer(serializers.ModelSerializer):
    class Meta:
        from .models import ErrorReport  # Import dentro del método para evitar ciclos
        model = ErrorReport
        fields = ['id', 'code', 'description', 'date']