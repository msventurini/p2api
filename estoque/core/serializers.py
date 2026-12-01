from rest_framework import serializers
from .models import PowerTool

class PowerToolSerializer(serializers.ModelSerializer):
    class Meta:
        model = PowerTool
        fields = '__all__'
