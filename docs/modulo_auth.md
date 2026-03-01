# Módulo: Autenticación y Control de Roles (Auth)

Este documento describe la implementación técnica del módulo de Autenticación del Sistema de Gimnasio.

## Propósito del Módulo
Controlar el acceso a las funciones del gimnasio mediante roles, y proveer una capa de seguridad moderna (JSON Web Tokens - JWT) que valide de manera agnóstica a los clientes que se conecten.

## Backend (FastAPI + SQLAlchemy)

### Modelos de Relación (Base de Datos)
Se ha creado la tabla principal `users` mediante SQLAlchemy.
- **`User` (`app/models/user.py`):**
    - `id`: Identificador principal (Integer, Autoincrementado).
    - `email`: Correo electrónico y usuario de acceso (String, Unique).
    - `hashed_password`: Contraseña encriptada unidireccionalmente usando `bcrypt`.
    - `full_name`: Nombre completo del trabajador admin/recepcionista.
    - `role`: Rol del usuario. Por defecto `"recepcionista"`. Admite `"admin"`.
    - `branch_id`: Columna opcional preparada para futuras instancias multisucursal.
    - `is_active`: Estado booleano.

### Endpoints (API)
Implementados en `app/api/v1/endpoints/auth.py`.

- **`POST /api/v1/auth/register`**
    - **Uso:** Crea un usuario en el sistema. Recibe un JSON (esquema Pydantic `UserCreate` con email, password, nombre y rol).
    - **Validación:** Verifica si el email ya existe y devuelve error HTTP 400.
    - **Seguridad:** Encripta instantáneamente el string `password` usando Passlib/Bcrypt antes de inyectarlo en DB.

- **`POST /api/v1/auth/login`**
    - **Uso:** Valida las credenciales ingresadas usando el protocolo estándar `OAuth2PasswordRequestForm` (donde el usuario se envía como formulario `username` y `password`).
    - **Respuesta:** Devuelve un JSON con el token JWT: `{"access_token": "eyJhb...", "token_type": "bearer"}`
    - **Seguridad:** El token expira después de 7 días (configurable en `core/config.py`).

### Esquemas de Datos (Pydantic)
- `UserCreate`: Valida que el email tenga un formato correcto (requiere `email-validator`) antes llegar a la base de datos.
- `UserResponse`: Asegura que NUNCA enviemos la contraseña (ni siquiera encriptada) serializándola de vuelta al cliente.

## Seguridad Continua
El archivo `app/api/deps.py` inyecta las dependencias necesarias. Todo endpoint futuro de clientes o POS verificará primero que el token enviado en los headers (`Authorization: Bearer <token>`) es válido, ha sido firmado con la llave secreta del servidor, y el token corresponde a un usuario activo.

## Frontend (Próximos Pasos)
- Diseño del Layout de Login principal.
- Utilización de `useAuthStore` en Pinia para guardar el String del JWT en LocalStorage.
- Interceptor en Axios que automáticamente inyecte el JWT en los Headers del HTTP en las siguientes peticiones.
