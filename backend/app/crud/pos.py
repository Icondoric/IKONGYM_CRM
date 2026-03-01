from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.pos import Product, Sale
from app.schemas.pos import ProductCreate, ProductUpdate, SaleCreate

def get_products(db: Session, skip: int = 0, limit: int = 100) -> List[Product]:
    return db.query(Product).filter(Product.is_active == True).offset(skip).limit(limit).all()

def get_product(db: Session, product_id: int) -> Optional[Product]:
    return db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()

def create_product(db: Session, obj_in: ProductCreate) -> Product:
    db_obj = Product(**obj_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_product(db: Session, db_obj: Product, obj_in: ProductUpdate) -> Product:
    update_data = obj_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def execute_sale(db: Session, obj_in: SaleCreate, seller_id: int) -> Sale:
    product = get_product(db, product_id=obj_in.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found or inactive.")
        
    if product.stock < obj_in.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock available.")
    
    # Restar Inventario
    product.stock -= obj_in.quantity
    db.add(product)
    
    # Calcular Total (congele el precio de hoy)
    total = product.price * obj_in.quantity
    
    db_sale = Sale(
        product_id=obj_in.product_id,
        quantity=obj_in.quantity,
        total_price=total,
        seller_id=seller_id
    )
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale
