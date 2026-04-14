# Proyecto Módulo 6 - Sistema de Gestión de Tareas

El presente documento describe el funcionamiento e instalación del proyecto final del Módulo 6. El proyecto consiste en el desarrollo de una aplicación web para administrar proyectos y sus respectivas tareas, implementado con el framework Django de Python.

## Descripción de la aplicación

La plataforma permite el registro de nuevos usuarios y la administración integral de proyectos. Por motivos de seguridad y privacidad, las vistas han sido restringidas mediante el uso de Mixins (LoginRequiredMixin y UserPassesTestMixin), garantizando que un usuario registrado solo pueda visualizar, editar o eliminar la información que él mismo ha creado.

La base de datos se estructura operando bajo los siguientes modelos:
* Proyecto: Contiene la información principal de los proyectos y está vinculado directamente con el usuario creador.
* Tarea: Corresponde a los requisitos específicos asignados dentro de cada proyecto.

Adicionalmente, las plantillas visuales están construidas utilizando Bootstrap 5, lo que facilita una navegación más ordenada por medio de formularios dinámicos y menús de acceso.

## Proceso de instalación local

Para revisar el código y ejecutar el proyecto en un entorno local, se deben seguir los siguientes pasos técnicos en la terminal:

1. Ingresar a la carpeta principal del proyecto y generar un nuevo entorno virtual:
python -m venv venv

2. Activar el entorno virtual (ejecución en sistemas Windows):
venv\Scripts\activate

3. Obtener e instalar las dependencias requeridas para el funcionamiento (framework e integraciones visuales y de pruebas):
pip install django django-bootstrap-v5 pytest-django

4. Efectuar la creación y posterior migración de las tablas correspondientes hacia la base de datos (se usa SQLite por defecto):
python manage.py makemigrations
python manage.py migrate

5. Levantar el servicio a través del servidor de desarrollo de Django:
python manage.py runserver

Al finalizar, la aplicación web estará disponible accediendo a través del navegador web a la dirección http://localhost:8000. Desde allí será posible generar un usuario de prueba para recorrer el sistema operativo en su totalidad.

## Pruebas de Calidad

El proyecto contempla una serie de pruebas unitarias cuyo objetivo es verificar la validez principal de la conexión con base de datos, además de asegurar que los permisos para no usuarios arrojen errores de validación. 

Dichas comprobaciones pueden ejecutarse con el comando:
python manage.py test gestion
