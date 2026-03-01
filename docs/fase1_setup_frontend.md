# Documentación: Fase de Setup del Frontend

Esta es la documentación de la fase inicial (Setup) para el cliente frontend del Sistema de Gimnasio.

## Propósito del Módulo
El proyecto Frontend está diseñado para ofrecer una interfaz responsiva, modular y autogestionada usando Vue 3. La arquitectura "Feature-Sliced Design" previene el acoplamiento y facilita la adición de nuevas funciones (Ej. Módulo de Pagos o POS).

## Tecnologías Implementadas
- **Vue 3:** Con Composition API (cripto estándar).
- **Vite:** Empaquetador extremadamente rápido para desarrollo y producción.
- **Tailwind CSS:** Framework de utilidades para un diseño premium, escalable y moderno.
- **Pinia:** State management centralizado dividido por módulos / features.
- **Vue Router:** Enrutamiento del lado del cliente.
- **Axios:** Cliente HTTP para comunicación fluida e interceptión de tokens hacia FastAPI.

## Estructura de Carpetas (En desarrollo)
- `/src/core`: Configuraciones base (Axios intercepters, Router).
- `/src/shared/ui`: Componentes estúpidos (`Dumb Components`) reutilizables estilizados con Tailwind (Botones, Tarjetas).
- `/src/features`: Donde residirán los módulos lógicos (`Auth`, `Memberships`, `POS`). Independientes el uno del otro.

## Siguientes Pasos (Next Steps)
- Limpiar el código boilerplate proveído por Vite.
- Instalar Tailwind CSS y configurarlo.
- Configurar Pinia y Vue Router.
