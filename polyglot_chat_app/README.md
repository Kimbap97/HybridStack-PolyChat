# Polyglot Chat App

Una aplicación de chat completa que integra múltiples tecnologías: Python (Flask), JavaScript, HTML/CSS, SQL (SQLite), MongoDB, C++, y Docker.

## Tecnologías
- **Backend**: Python con Flask
- **Base de datos**: SQLite para usuarios, MongoDB para mensajes
- **Frontend**: HTML, CSS, JavaScript
- **Utilidad**: C++ para logging
- **Contenedor**: Docker

## Instalación y Ejecución

1. Instala Docker y Docker Compose.

2. Clona o navega al directorio del proyecto.

3. Ejecuta:
   ```
   docker-compose up --build
   ```

4. Abre http://localhost:5000 en tu navegador.

## Uso
- Ingresa un nombre de usuario para iniciar sesión.
- Envía mensajes en el chat.
- Los mensajes se almacenan en MongoDB, usuarios en SQLite.

## C++ Logger
Compila y ejecuta `logger.cpp` para registrar mensajes en un archivo de log.

## Estructura
- `app.py`: Servidor Flask
- `models.py`: Gestión de base de datos
- `templates/index.html`: Página principal
- `static/`: CSS y JS
- `logger.cpp`: Programa C++ para logging
- `Dockerfile`: Contenedor para la app
- `docker-compose.yml`: Servicios (app y MongoDB)