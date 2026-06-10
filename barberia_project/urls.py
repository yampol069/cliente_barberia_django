"""
URL configuration for barberia_project project.
"""
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from clientes import views as clientes_views
from clientes import api  # ← Importar las APIs
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # ... tus URLs ...
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # URLs de la app clientes
    path('', include('clientes.urls')),
    
    # Autenticación
    path('login/', auth_views.LoginView.as_view(template_name='clientes/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('registro/', clientes_views.registro, name='registro'),
    
    # ========================================
    # APIs (NUEVO)
    # ========================================
    path('api/servicios/', api.listar_servicios, name='api_servicios'),
    path('api/barberos/', api.listar_barberos, name='api_barberos'),
    path('api/mis-turnos/', api.mis_turnos, name='api_mis_turnos'),
    path('api/reservar/', api.reservar_turno_api, name='api_reservar'),
]