from django.shortcuts import render

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import PowerTool
from .serializers import PowerToolSerializer


class PowerToolViewSet(viewsets.ModelViewSet):
    queryset = PowerTool.objects.all()
    serializer_class = PowerToolSerializer

    @action(detail=False, methods=['get'], url_path='fabricante/(?P<nome>[^/.]+)')
    def por_fabricante(self, request, nome=None):
        tools = self.queryset.filter(brand_icontains=nome)
        serializer = self.get_serializer(tools, many=True)
        return Response(serializer.data)
