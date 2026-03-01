# Módulo: Suscripciones y Pagos (Memberships)

Este documento describe la implementación técnica del módulo responsable de controlar los planes financieros y el vencimiento de accesos de los clientes del Sistema de Gimnasio.

## Propósito del Módulo
Permitir a los administradores crear tipos de membresías (Mensual, Anual, Pase Diario) con duraciones fijas. Facilitar a los recepcionistas el cobro de estas membresías y automatizar el cálculo de la fecha de expiración (`valid_until`) de cada gimnasio.

## Backend (FastAPI + SQLAlchemy)

### Modelos de Base de Datos
- **`MembershipType` (`app/models/membership.py`)**: Catálogo de planes.
    - `name`: Nombre descriptivo (ej. "Mensualidad Gold").
    - `price`: Costo del plan.
    - `duration_days`: Días de duración automática (ej. 30).
- **`Payment` (`app/models/membership.py`)**: Historial inmutable de cobros.
    - `client_id`: ID del usuario que paga (relación con Cliente).
    - `membership_type_id`: El plan comprado.
    - `amount_paid`: Lo que efectivamente se cobró.
    - `valid_until`: Fecha automatizada donde vence el pase.

### Lógica de Negocio: Cálculo de Vencimientos
La inteligencia reside en `app/crud/membership.py` en la función `create_payment`.
1.  Cuando se registra un pago, el sistema busca si el cliente ya tiene una membresía previa activa.
2.  **Si NO TIENE activa:** La membresía comienza hoy y suma los `duration_days` al día en curso.
3.  **Si TIENE una membresía y aún no vence (Pago por adelantado):** El sistema NO comienza a contar desde hoy, sino que se anexa a la *fecha de término de su plan activo*. Esto fomenta que los clientes puedan pagar su mensualidad días antes de vencer sin "perder" los días que les sobraban.

### Endpoints (API)
- **`/api/v1/memberships/types` (GET/POST)**: Listar y crear planes (Creación exclusiva Admin).
- **`/api/v1/memberships/payments` (POST)**: Registrar un cobro a un cliente. Requiere que el Recepcionista envíe el Token JWT para registrar qué empleado hizo el cobro (`recorded_by_id`).

## Frontend (Próximos Pasos)
- Interfaz gráfica en Vue con Pinia para listar los planes.
- "Kiosco" o Semáforo Simple: Ventana rápida que consume `/payments/client/{id}` para mostrar en pantalla completa si un usuario está moroso o al día.
