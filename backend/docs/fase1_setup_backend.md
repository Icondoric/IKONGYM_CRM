# Documentación: Fase de Setup del Backend

Esta es la documentación de la fase inicial (Setup) para el servidor de backend del Sistema de Gimnasio.

## Propósito del Módulo
La inicialización del framework FastAPI provee las bases sobre las que se construirán todos los módulos del gimnasio. Esto incluye:
- El punto de entrada principal del servidor (`main.py`).
- Configuración de dependencias base (Requirements).
- Organización inicial de carpetas mediante el patrón Domain-Driven Design (DDD).

## Tecnologías Implementadas
- **FastAPI:** Core framework asíncrono.
- **Uvicorn:** Servidor ASGI para despliegue de la API.
- **SQLAlchemy & Alembic:** ORM base y sistema de migraciones (aún sin modelos inicializados).
- **Pydantic:** Validación de schemas base.

## Estructura de Carpetas Generada
- `/app`: Carpeta raíz protegiendo el código fuente.
- `/app/api`: Agrupaciones de endpoints versionados (`/v1`).
- `/app/core`: Configuraciones (CORS, JWT, DB engine).
- `/app/models`: Definciones ORM (Clases de la Base de Datos).
- `/app/schemas`: Modelos de validación (Pydantic).
- `/app/crud`: Operaciones atómicas de base de datos.
- `/docs`: Documentaciones Markdown en progreso, por directriz del proyecto.

## Siguientes Pasos (Next Steps)
- Configurar la conexión base a SQLite en `/core`.
- Inicializar las migraciones con Alembic.
