from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import PersonaViewSet

router = DefaultRouter()
router.register(r'personas', PersonaViewSet)  # Endpoint: /personas/

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),  # Todas las rutas de la API
]