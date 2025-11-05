from django.contrib import admin
from .models import Paciente, Cita

# Registramos los modelos aquí para que aparezcan en /admin

@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('nombre_completo', 'identificacion', 'contacto', 'fecha_registro')
    search_fields = ('nombre_completo', 'identificacion')

@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'medico_asignado', 'fecha_hora_cita', 'estado_asistencia')
    list_filter = ('estado_asistencia', 'fecha_hora_cita', 'medico_asignado')
    search_fields = ('paciente__nombre_completo', 'medico_asignado__username')