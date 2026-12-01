from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PowerToolViewSet

router = DefaultRouter()
router.register('powertools', PowerToolViewSet, basename='power tool')

urlpatterns = [
    path('', include(router.urls)),
]