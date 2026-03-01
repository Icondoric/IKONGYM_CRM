# Módulo: Control de Acceso Físico (AccessLog)

Este documento describe la implementación técnica del módulo responsable de validar las entradas de los usuarios al recinto físico del gimnasio.

## Propósito del Módulo
Registrar a qué hora y qué usuario (DNI) intentó entrar y qué usuario superó exitosamente la validación de deuda, proveyendo a la Recepcionista un panel gigante (Kiosco) claro que indica si debe o no abrir el torniquete/puerta. 

## Backend (FastAPI + SQLAlchemy)

### Modelo de Base de Datos
- **`AccessLog` (`app/models/access.py`)**: Historial inmutable de auditoría.
    - `client_id`: ID del usuario que intenta acceder.
    - `access_time`: Datetime de cuándo escaneó su identidad.
    - `access_granted`: Booleano (Traspasó o no traspasó).
    - `denial_reason`: Justificación de rechazo ("Cliente Inactivo", "Membresía Vencida").

### Lógica de Negocio: Algoritmo de Acceso (`app/crud/access.py`)
1.  **DNI en BD**: Se evalúa primero que el DNI siquiera exista en la Tabla Clientes. Si no existe, se rechaza sin un `client_id`.
2.  **Estado Activo**: Verifica que el administrador no haya puesto al cliente en Soft-Delete (`is_active` = False).
3.  **Membresía**: Recorre todo el historial de Pagos del usuario buscando aquel cuya `valid_until` sea mayor al segundo actual (`datetime.utcnow()`).
    - Si lo encuentra, otorga luz verde y calcula los *días restantes* en el ticket devuelto a Frontend.
    - Si no, luz roja y registra la mora.

### Endpoints (API)
- **`/api/v1/access/verify` (POST)**: Recibe el `DNI` en un Pydantic Model (`AccessRequest`). Devuelve la estructura `AccessResponse` que la Pantalla usará para dibujar un color u otro.

## Frontend (Próximos Pasos)
- Diseño del componente Kiosco. El cajero podrá usar un escáner genérico de códigos de barra (que actúan inyectando el String del DNI + Enter directamente al input del cliente) o teclearlo a mano.
- Añadir el Store `access.store.ts` para manejar esta petición aislada al backend.
