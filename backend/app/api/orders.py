from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.db import models
from app.schemas import schemas
from app.api import deps
from app.db.session import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[schemas.OrderResponse])
def read_user_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(deps.get_current_active_user)
):
    orders = db.query(models.Order).filter(models.Order.user_id == current_user.id).offset(skip).limit(limit).all()
    return orders

@router.post("/", response_model=schemas.OrderResponse)
def create_order(
    order_in: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(deps.get_current_active_user)
):
    # Calculate total and check stock
    total_amount = 0.0
    order_items = []
    
    for item in order_in.items:
        product = db.query(models.Product).filter(models.Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        if product.stock < item.quantity:
            raise HTTPException(status_code=400, detail=f"Not enough stock for product {product.name}")
            
        total_amount += product.price * item.quantity
        order_items.append({
            "product": product,
            "quantity": item.quantity,
            "price_at_time": product.price
        })

    # Create order
    db_order = models.Order(
        user_id=current_user.id,
        total_amount=total_amount,
        status="pending"
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    # Create order items and update stock
    for item_data in order_items:
        db_item = models.OrderItem(
            order_id=db_order.id,
            product_id=item_data["product"].id,
            quantity=item_data["quantity"],
            price_at_time=item_data["price_at_time"]
        )
        db.add(db_item)
        
        # Update stock
        item_data["product"].stock -= item_data["quantity"]
        db.add(item_data["product"])
        
    db.commit()
    db.refresh(db_order)
    return db_order
