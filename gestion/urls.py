from django.urls import path
from . import views

urlpatterns = [
    # AÑADE ESTA LÍNEA:
    # La cadena vacía '' significa la raíz de la app 'gestion/'
    path('', views.dashboard, name='dashboard'), 
    
    # Esta línea ya la tenías:
    path('reporte/', views.reporte_inasistentes, name='reporte_inasistentes'),
    path('reporte/programadas/', views.reporte_programadas, name='reporte_programadas'),
    
    path('logout/', views.logout_view, name='logout'), 
    path('login/', views.login_view, name='login'),
]