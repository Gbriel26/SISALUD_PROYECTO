from django.shortcuts import render, redirect
from .models import Cita
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

# --- Vista 1 (La que ya tenías) ---
@login_required 
def reporte_inasistentes(request):
    """
    Esta vista busca en la base de datos...
    """
    citas_inasistentes = Cita.objects.filter(
        estado_asistencia='NO_ASISTIO'
    ).order_by('-fecha_hora_cita') 

    context = {
        'citas': citas_inasistentes,
        'titulo_pagina': 'Reporte de Pacientes Inasistentes'
    }
    
    return render(request, 'gestion/reporte_inasistentes.html', context)


# --- Vista 2 (La nueva) ---
# ¡ESTA LÍNEA DEBE EMPEZAR EN LA COLUMNA 1, SIN ESPACIOS!
@login_required 
def dashboard(request):
    """
    Muestra la página de inicio (Dashboard)...
    """
    
    # Esta parte sí va indentada, porque pertenece a 'dashboard'
    context = {
        'titulo_pagina': 'Página de Inicio - SISALUD',
        'usuario': request.user 
    }
    
    return render(request, 'gestion/dashboard.html', context)

# --- VISTA 3: Logout ---
# Esta será nuestra propia vista para cerrar sesión

def logout_view(request):
    """
    Cierra la sesión del usuario y lo redirige a la página de inicio (dashboard).
    """
    logout(request)
    # 'dashboard' es el 'name' que le dimos a nuestra URL de inicio en urls.py
    return redirect('dashboard')

# --- VISTA 4: Reporte de Citas Programadas ---

@login_required
def reporte_programadas(request):
    """
    Esta vista busca en la base de datos todas las citas marcadas como "Programada"
    y las envía a una plantilla HTML para mostrarlas.
    """
    
    # 1. La Consulta: Filtramos por 'PROGRAMADA'
    citas_programadas = Cita.objects.filter(
        estado_asistencia='PROGRAMADA'
    ).order_by('fecha_hora_cita') # Ordenamos de la más próxima a la más lejana

    # 2. El Contexto: Preparamos los datos
    context = {
        'citas': citas_programadas,
        'titulo_pagina': 'Reporte de Citas Programadas'
    }
    
    # 3. La Respuesta: Renderizamos una NUEVA plantilla HTML
    return render(request, 'gestion/reporte_programadas.html', context)