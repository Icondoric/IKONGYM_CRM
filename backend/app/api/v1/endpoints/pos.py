from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user, get_current_admin_user
from app.models.user import User
from app.schemas.pos import ProductCreate, ProductUpdate, ProductResponse, SaleCreate, SaleResponse
from app.crud import pos as crud_pos

router = APIRouter()

# --- PRODUCTS (Inventario) ---
@router.get("/products", response_model=List[ProductResponse])
def read_products(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user)
) -> Any:
    return crud_pos.get_products(db, skip=skip, limit=limit)

@router.post("/products", response_model=ProductResponse)
def create_product(
    *,
    db: Session = Depends(get_db),
    product_in: ProductCreate,
    current_user: User = Depends(get_current_admin_user) # Solo el jefe sube productos
) -> Any:
    return crud_pos.create_product(db, obj_in=product_in)

@router.put("/products/{product_id}", response_model=ProductResponse)
def update_product_stock_or_price(
    *,
    db: Session = Depends(get_db),
    product_id: int,
    product_in: ProductUpdate,
    current_user: User = Depends(get_current_admin_user) # Solo el jefe edita precios/stock manual
) -> Any:
    product = crud_pos.get_product(db, product_id=product_id)
    if not product:
         raise HTTPException(status_code=404, detail="Product not found")
    return crud_pos.update_product(db, db_obj=product, obj_in=product_in)

# --- SALES (Punto de Venta) ---
@router.post("/sales", response_model=SaleResponse)
def create_sale(
    *,
    db: Session = Depends(get_db),
    sale_in: SaleCreate,
    current_user: User = Depends(get_current_active_user) # La recepcionista SÍ puede vender
) -> Any:
    return crud_pos.execute_sale(db, obj_in=sale_in, seller_id=current_user.id)
