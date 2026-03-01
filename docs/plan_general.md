# Análisis de Arquitectura y Tecnologías para un Sistema de Gimnasio

A continuación, presento la versión actualizada del análisis para el sistema de gestión de gimnasio, adaptado a los módulos requeridos, el stack tecnológico seleccionado (Vue + Tailwind + Pinia para Frontend, y FastAPI + SQLite/Supabase para Backend), un enfoque fuerte en modularidad y la estrategia de documentación progresiva.

## 1. Módulos Principales del Sistema

El sistema estará enfocado en la gestión administrativa y operativa del gimnasio.

*   **Módulo de Gestión de Usuarios (CRM):**
    *   Roles: Administradores, Recepcionistas y Clientes.
    *   Funciones: Registro de clientes, perfiles con datos básicos, y control de estado (activo/inactivo/moroso).
*   **Módulo de Control de Acceso:**
    *   Funciones: Registro de entradas y salidas para validar quién está al día con sus pagos.
*   **Módulo de Suscripciones y Pagos:**
    *   Funciones: Gestión de membresías (mensual, anual, pase diario), registro de pagos, control de vencimientos y corte de acceso a morosos.
*   **Módulo de Punto de Venta (POS) / Inventario:**
    *   Funciones: Venta de productos en recepción (agua, suplementos, mercancía) y control básico de stock.
*   **Módulo de Reportes y Dashboard Administrativo:**
    *   Funciones: Vista rápida de ingresos, cantidad de clientes activos vs. inactivos y reportes de ventas.

---

## 2. Tecnologías (Stack Tecnológico Seleccionado)

### Frontend (Panel Administrativo Web)
*   **Framework:** **Vue.js** (Vue 3 con Composition API). Excelente elección por su reactividad y rendimiento.
*   **Estilos:** **Tailwind CSS**. Permitirá construir un diseño moderno y responsivo escribiendo clases utilitarias de forma rápida.
*   **Gestión de Estado:** **Pinia**. Es el estándar oficial moderno para Vue. Es mucho más ligero, intuitivo e integrado con TypeScript que Vuex/Redux.
*   **Aplicación Móvil:** Por ahora **NO habrá aplicación web/móvil para clientes**. En una fase futura, se desarrollará nativamente usando **Flutter**.

### Backend (Lógica del Servidor)
*   **Framework:** **Python (FastAPI)**. Brinda un desarrollo extremadamente rápido, documentación automática (Swagger) y un alto rendimiento.

### Base de Datos
*   **Desarrollo Local:** **SQLite**. Ideal para arrancar rápido sin servidores adicionales.
*   **Producción / Despliegue:** **Supabase** (PostgreSQL). Permitirá un paso fluido a producción aprovechando todo el ecosistema de PostgreSQL en la nube.

---

## 3. Estrategia de Documentación Progresiva

Para mantener el proyecto organizado y facilitar el mantenimiento futuro, **se redactará un archivo Markdown (`.md`) específico para cada módulo a medida que este sea desarrollado**.

Cada documento de módulo incluirá:
1.  **Descripción General y Propósito:** Qué hace el módulo y su flujo de negocio.
2.  **Endpoints del Backend (FastAPI):** Rutas, métodos (GET, POST), parámetros esperados y respuestas de la API relacionadas con ese dominio.
3.  **Modelos de Base de Datos:** Descripción de las tablas en SQLite/Supabase y sus relaciones.
4.  **Estructura Frontend:** Qué componentes de Vue interactúan en el módulo y qué estado administra su store de Pinia.
5.  **Reglas de Negocio:** Lógica crítica (ej. cómo se calcula exactamente la mora de un usuario o cuándo se bloquea el acceso).

*Esto asegurará que cualquier persona (o herramienta de IA) que revise el proyecto en el futuro pueda entender cada pieza por separado sin tener que leer todo el código fuente.*

---

## 4. Buenas Prácticas de Programación (Foco en Modularidad)

El objetivo principal aquí es evitar el "Código Espagueti" garantizando que los módulos sean independientes.

### Frontend Modular (Vue 3 + Pinia + Tailwind)

**1. Estructura de Carpetas Orientada a Funcionalidad (Feature-Sliced Design):**
Agrupa por funcionalidad en lugar de tipo de archivo técnico:
```text
src/
├── core/                # Cosas globales: router, axios config, layout principal.
├── shared/              # UI genérica (Botones, Modales, Inputs con Tailwind) usada por todos.
└── features/            # ¡Aquí vive la modularidad real!
    ├── Auth/            # Todo lo de Login/Roles
    ├── Memberships/     # Todo lo de Suscripciones y Pagos
    └── Pos/             # Todo lo del Punto de Venta
```

**2. Tiendas de Pinia (Stores) Desacopladas:**
*   Crea un store para *cada Feature* (Ej. `useMembershipsStore`).
*   Un store no debería importar ni modificar el estado de otro store directamente para evitar acoplamiento.

**3. Componentes Inteligentes vs Tontos (Presentational & Container Pattern):**
*   **Tontos (`shared/ui`):** Componentes visuales genéricos sin lógica de negocio, basados en Tailwind. Reciben `props` y emiten `emits`.
*   **Inteligentes (`features/`):** Vistas que conectan Pinia y las APIs con la UI.

### Backend Modular (FastAPI + SQLAlchemy)

**1. Arquitectura de Dominio (Domain-Driven Design):**
Divide la API por áreas lógicas:
```text
app/
├── core/              # Configuración global, BD y Seguridad.
└── api/
    └── v1/
        ├── auth/      # Rutas, modelos y crud de Autenticación.
        ├── pos/       # Rutas, modelos y crud del POS.
        └── users/     # Rutas, modelos y crud del CRM.
```

**2. Agnosticismo de Base de Datos (SQLAlchemy):**
Conecta mediante `DATABASE_URL` para que el código Python sea idéntico tanto en desarrollo (SQLite) como en producción (Supabase). Usar Alembic para migraciones sincronizadas.

**3. Inyección de Dependencias:**
Aprovechar `Depends()` en FastAPI para inyectar sesiones de base de datos y validación de usuarios en cada ruta de forma aislada.
