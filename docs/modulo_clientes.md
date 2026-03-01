# Módulo: Gestión de Clientes (CRM)

Este documento describe la implementación técnica del módulo de Control de Clientes del Sistema de Gimnasio.

## Propósito del Módulo
Registrar, listar y editar a los usuarios (gimnastas) que asisten al local. La funcionalidad de "eliminación" está restringida exclusivamente a los administradores para mantener la trazabilidad de los ingresos de recepcionistas (se usa _soft delete_ cambiándolos a inactivos, no se borran permanentemente de la tabla).

## Backend (FastAPI + SQLAlchemy)

### Modelo de Base de Datos
- **`Client` (`app/models/client.py`)**  
    - `id`: Integer (PK).  
    - `dni`: Documento de identidad (Único).  
    - `first_name`, `last_name`, `phone`, `email`.  
    - `birth_date`: Obligatorio (Date) - Permite control futuro de promociones o edad mínima.  
    - `photo_url`: URL física referenciando a AWS S3 o al disco local.  
    - `is_active`: Booleano (Soft Delete).

### Rutas API (CRUD)
Se ubican en `/api/v1/clients` e inyectan el token JWT a través de `Depends(get_current_active_user)` asumiendo la sesión iniciada del trabajador del gimnasio.

- **`GET /`**: Lista a los clientes activos (`Recepcionistas`/`Admin`).
- **`POST /`**: Agrega al cliente verificando que el `DNI` no esté duplicado en el sistema.
- **`PUT /{id}`**: Permite actualización de campos parciales.
- **`DELETE /{id}`**: Ejecuta el Soft-Delete y usa `Depends(get_current_admin_user)`, lanzando error de permiso 403 HTTP si el trabajador que hace la petición es solo un recepcionista.

## Frontend (Próximos Pasos)
- Crear el diseño del Layout Admin (`Sidebar`, `Header` o NavBar superior).
- Vista `ClientsView.vue` usando las tablas nativas construidas con Tailwind CSS para mostrar la lista de los usuarios y si están Inactivos/Activos.
- Crear Modales interactivos (o Formularios a pantalla dividida) para Editar / Añadir Clientes.
