#  SISALUD — Sistema Web para Gestión de Citas Médicas

Este proyecto es un Sistema de Información Web desarrollado en parte administrativa como entregable final para la asignatura "Administración de los Sistemas de Información". El sistema, construido con Python y Django, permite a un centro de salud comunitario gestionar el registro de pacientes, programar citas y realizar un seguimiento de la asistencia.

## Características Principales

* **Panel de Administración (Backend):** Interfaz segura para que el rol "Administrativo" gestione pacientes y citas.
    * Crear, leer, actualizar y eliminar pacientes.
    * Programar, modificar y cancelar citas médicas.
    * Marcar la asistencia del paciente ("Asistió" o "No Asistió").
    * Gestión de usuarios del sistema (creación de cuentas para Médicos y Administrativos).
* **Dashboard de Usuario (Frontend):** Panel principal "amigable" para todos los usuarios.
    * Menú de navegación principal.
    * Botones de acceso rápido a los diferentes módulos.
    * Lógica de roles: oculta el panel de gestión a usuarios que no son "Staff".
* **Módulo de Reportes (Frontend):** Vistas de solo lectura para el "Personal Médico".
    * Reporte de Pacientes Inasistentes.
    * Reporte de Citas Programadas.
* **Autenticación Segura:** Sistema de Login y Logout funcional que protege todas las vistas.

---

## Tecnologías Utilizadas

* **Backend:** Python 3, Django 5.x
* **Base de Datos:** SQLite 3 (configuración por defecto de Django)
* **Frontend:** Plantillas de Django (HTML5), CSS3, Bootstrap 5, Bootstrap Icons
* **Control de Versiones:** Git y GitHub
* **Entorno de Desarrollo:** Visual Studio Code

---

## Instrucciones de Instalación y Ejecución

Siga estos pasos para ejecutar el proyecto en un entorno de desarrollo local.

### 1. Prerrequisitos

* [Python 3.10](https://www.python.org/downloads/) o superior.
* [Git](https://git-scm.com/downloads) para clonar el repositorio.

### 2. Clonar el Repositorio


Abra una terminal y clone este repositorio en su máquina local:

git clone [https://github.com/Gbriel26/SISALUD_PROYECTO]
cd SISALUD_PROYECTO

# 3 Crear el entorno virtual
python -m venv venv

# Activar en Windows
.\venv\Scripts\activate

# Activar en macOS/Linux
source venv/bin/activate

### 4. Instalar las Dependencias

Instale todas las librerías necesarias (como Django) que están listadas en requirements.txt

pip install -r requirements.txt

### 5. Configurar la Base de Datos

Ejecute las migraciones para crear las tablas en el archivo db.sqlite3 (se creará automáticamente):

python manage.py migrate

### 6. Crear un Superusuario

Para poder iniciar sesión, debe crear un "superusuario" (su cuenta de administrador principal):

python manage.py createsuperuser

### 7. Ejecutar el Servidor

En hora buena estas listo para ejecutar el servidor con el siguiente codigo dentro de la terminal 

python manage.py runserver

### 8. Acceder al Sistema
Abra su navegador web y vaya a la siguiente dirección:

http://127.0.0.1:8000/

Inicie sesión con el superusuario que creó en el paso 6.

 