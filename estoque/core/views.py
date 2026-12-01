from django.shortcuts import render

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import PowerTool
from .serializers import PowerToolSerializer


class PowerToolViewSet(viewsets.ModelViewSet):
    queryset = PowerTool.objects.all()
    serializer_class = PowerToolSerializer

    @action(detail=False, methods=['get'], url_path='brand/(?P<brand>[^/.]+)')
    def por_brand(self, request, brand=None):
        tools = self.queryset.filter(brand__icontains=brand)
        serializer = self.get_serializer(tools, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='ano/(?P<ano>[0-9]+)')
    def por_ano(self, request, ano=None):
        tools = self.queryset.filter(ano=ano)
        serializer = self.get_serializer(tools, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='tipo/(?P<tipo>[^/.]+)')
    def por_tipo(self, request, tipo=None):
        tools = self.queryset.filter(tipo__icontains=tipo)
        serializer = self.get_serializer(tools, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='marketing_name/(?P<marketing_name>[^/.]+)')
    def marketing_name(self, request, marketing_name=None):
        tools = self.queryset.filter(marketing_name__icontains=marketing_name)
        serializer = self.get_serializer(tools, many=True)
        return Response(serializer.data)