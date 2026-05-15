# PC Master Blog - Proyecto Final Django 💻

Este proyecto es la entrega final para el curso de Python/Django. Se trata de una aplicación web estilo blog enfocada en el hardware de PC, periféricos y setups. Los usuarios pueden registrarse, crear perfiles, publicar reseñas de componentes con imágenes, buscar contenido y enviarse mensajes privados.

## 🚀 Funcionalidades Principales (Requisitos Cumplidos)

* Sistema de Usuarios (Accounts):
  - Registro de usuarios (requiere email).
  - Login, Logout y Cambio de Contraseña.
  - Perfil de usuario extendido (Avatar, Biografía y Link externo).
  - Edición de perfil protegida.
* Blog y Reseñas (Pages):
  - Operaciones CRUD completas (Crear, Leer, Actualizar, Borrar) para el modelo Post.
  - Buscador integrado (filtra por título, subtítulo o contenido).
  - Manejo de imágenes y texto enriquecido (CKEditor).
  - Protección de vistas: solo el autor original puede editar o borrar su publicación.
* Mensajería Privada (Messenger):
  - Bandeja de entrada con mensajes recibidos y enviados.
  - Formulario para enviar mensajes directos a otros usuarios registrados de la plataforma.
* Diseño y UI:
  - Uso de Herencia de Templates con un base.html.
  - Interfaz responsiva utilizando Bootstrap 5.
  - Alertas dinámicas del sistema (éxito/error) integradas al frontend.
  - Sistema completamente configurado en español (es-ar) con zona horaria local.

## 🛠️ Tecnologías Utilizadas
* Python 3
* Django 
* SQLite3 (Base de datos por defecto)
* Bootstrap 5 (Frontend)
* Pillow (Manejo de imágenes)
* Django-CKEditor (Texto enriquecido)

## ⚙️ Instalación y Uso (Guía paso a paso)

Para correr este proyecto de forma local en tu computadora, sigue estas instrucciones copiando y pegando los comandos en tu terminal:

1. Clonar el repositorio:
Abre tu terminal y clona este proyecto en la carpeta que prefieras:
    git clone https://github.com/Joaquin-Spero/ProyectoFInalPython.git

Luego, ingresa a la carpeta del proyecto:
    cd nombre-de-la-carpeta

2. Crear y activar el entorno virtual:
Es importante aislar las dependencias del proyecto. Ejecuta:
    python -m venv venv

Para activar el entorno virtual, usa el comando correspondiente a tu sistema operativo.
En Windows:
    venv\Scripts\activate
En macOS / Linux:
    source venv/bin/activate

3. Instalar las dependencias:
Con el entorno activado, instala todas las librerías necesarias:
    pip install -r requirements.txt

4. Aplicar las migraciones a la base de datos:
Prepara la base de datos ejecutando estos comandos:
    python manage.py makemigrations
    python manage.py migrate

5. Crear un superusuario (Recomendado):
Para poder ingresar al panel de administración de Django y gestionar el blog:
    python manage.py createsuperuser

6. Correr el servidor local:
Finalmente, enciende el motor del proyecto:
    python manage.py runserver

El proyecto estará disponible en tu navegador ingresando a: http://127.0.0.1:8000/

---
Desarrollado por Joaquín Spero