# Módulo: Punto de Venta (POS) / Inventario Básico

Este documento describe la arquitectura del sistema de ventas interno del gimnasio, utilizado para comercializar suplementos, bebidas, toallas u otros bienes.

## Propósito del Módulo
Permitir a la Recepcionista generar tickets de venta (`Sale`) de productos que se extraen de un mini-inventario (`Product`). Separa claramente los privilegios: el administrador carga productos y precios, mientras que el recepcionista solo ejecuta la transacción.

## Backend (FastAPI + SQLAlchemy)

### Modelos de Base de Datos (`app/models/pos.py`)
- **`Product`**: Catálogo físico.
    - `name`, `price`, `image_url`.
    - `stock`: Cantidad entera disponible para vender.
- **`Sale`**: Transacción o "Ticket" emitido.
    - `product_id`: Bien vendido.
    - `quantity`: Cantidad vendida.
    - `total_price`: Precio congelado *al momento de venta*. Si mañana el administrador sube el precio de la botella de agua de $2 a $3, el historial de ticket antiguo debe preservar matemáticamente que se cobró $2. Evita inconsistencia contable.
    - `seller_id`: Obrero que cobró en la caja registradora.

### Reglas de Negocio (`app/crud/pos.py`)
1.  **Deducción de Inventario (`execute_sale`)**: Al hacer un POST a `/sales`, la API comprueba el stock de ese producto específico (`Product.stock < obj_in.quantity`). Si la operación es matemáticamente posible, efectúa la resta y guarda el ticket. Si no hay stock suficiente, aborta la petición HTTP devolviendo un 400 Bad Request.

### Privilegios por Rol
- **Crear o Editar Producto (`/api/v1/pos/products`)**: Restringido mediante Inyección de Dependencia JWT (`Depends(get_current_admin_user)`). 
- **Ver Productos (`GET`) y Vender (`/api/v1/pos/sales`)**: Accesible a todos los empleados de la sucursal (`Depends(get_current_active_user)`).

## Frontend (Próximos Pasos)
- Crear el componente `POSView.vue` que liste tarjetas de producto (Grid Tailwind).
- Al hacer clic en una tarjeta, se acumula un "Carrito Temporal" en Pinia donde la recepcionista le suma la cantidad final. Con "Cobrar", se dispara el Array hacia Axios, creando múltiples registros `Sale`.
