from django.db import models
# Importamos el modelo User que Django ya trae por defecto.
# Este modelo manejará la autenticación (Administrativos, Médicos).
from django.contrib.auth.models import User

# --- Modelo Paciente ---
# Cumple con el objetivo de "Registro de Pacientes"

class Paciente(models.Model):
    """
    Representa a un paciente en el sistema.
    """
    nombre_completo = models.CharField(max_length=200, help_text="Nombre completo del paciente")
    identificacion = models.CharField(max_length=20, unique=True, help_text="Cédula o ID único")
    contacto = models.CharField(max_length=100, help_text="Teléfono o email de contacto")
    # Usamos TextField porque los antecedentes pueden ser un texto largo
    antecedentes = models.TextField(blank=True, null=True, help_text="Antecedentes médicos relevantes")
    # auto_now_add=True hace que se guarde automáticamente la fecha de creación
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Esta función es muy importante.
        Hace que en el panel de administración se muestre el nombre del paciente
        en lugar de "Paciente object (1)".
        """
        return self.nombre_completo

# --- Modelo Cita ---
# Cumple con los objetivos de "Gestión de Citas" y "Seguimiento de Asistencia"

class Cita(models.Model):
    """
    Representa una cita médica en el sistema.
    """
    
    # --- Opciones para el estado de la cita ---
    # Esto creará un menú desplegable, mucho mejor que texto libre.
    ESTADO_OPCIONES = [
        ('PROGRAMADA', 'Programada'),
        ('ASISTIO', 'Asistió'),
        ('NO_ASISTIO', 'No Asistió'),
        ('CANCELADA', 'Cancelada'),
    ]

    # --- Relaciones (ForeignKeys) ---
    
    # 1. Relación con Paciente:
    #    on_delete=models.CASCADE significa que si un paciente es eliminado,
    #    todas sus citas también se eliminarán automáticamente.
    paciente = models.ForeignKey(
        Paciente, 
        on_delete=models.CASCADE, 
        related_name="citas"
    )
    
    # 2. Relación con User (Médico):
    #    Limitamos las opciones solo a usuarios que pertenezcan al grupo "Médicos".
    #    on_delete=models.SET_NULL significa que si el médico es eliminado,
    #    la cita no se borra, pero este campo queda en Nulo (null=True).
    medico_asignado = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        related_name="citas_medicas",
        # Esto es una optimización para el admin:
        limit_choices_to={'groups__name': "Medicos"} 
    )

    # --- Campos de la Cita ---
    
    fecha_hora_cita = models.DateTimeField(help_text="Fecha y hora de la cita")
    
    estado_asistencia = models.CharField(
        max_length=10,
        choices=ESTADO_OPCIONES,
        default='PROGRAMADA',  # Toda nueva cita empieza como "Programada"
        help_text="Estado de asistencia del paciente a la cita"
    )
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Muestra información útil en el panel de administración.
        """
        # Formatea la fecha para que sea más legible
        fecha_formateada = self.fecha_hora_cita.strftime('%Y-%m-%d %H:%M')
        return f"Cita de {self.paciente.nombre_completo} - {fecha_formateada}"