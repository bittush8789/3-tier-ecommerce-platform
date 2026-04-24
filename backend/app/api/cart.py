from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict
import json

from app.schemas import schemas
from app.api import deps
from app.db import models
from app.db.session import redis_client

router = APIRouter()

def get_cart_key(user_id: int) -> str:
    return f"cart:{user_id}"

@router.get("/", response_model=List[schemas.CartItem])
def get_cart(
    current_user: models.User = Depends(deps.get_current_active_user)
):
    cart_key = get_cart_key(current_user.id)
    cart_data = redis_client.hgetall(cart_key)
    
    return [
        {"product_id": int(product_id), "quantity": int(quantity)}
        for product_id, quantity in cart_data.items()
    ]

@router.post("/", response_model=schemas.CartItem)
def add_to_cart(
    item: schemas.CartItem,
    current_user: models.User = Depends(deps.get_current_active_user)
):
    cart_key = get_cart_key(current_user.id)
    redis_client.hset(cart_key, str(item.product_id), item.quantity)
    # Set expiry to 7 days
    redis_client.expire(cart_key, 604800)
    
    return item

@router.delete("/{product_id}")
def remove_from_cart(
    product_id: int,
    current_user: models.User = Depends(deps.get_current_active_user)
):
    cart_key = get_cart_key(current_user.id)
    redis_client.hdel(cart_key, str(product_id))
    return {"message": "Item removed from cart"}

@router.delete("/")
def clear_cart(
    current_user: models.User = Depends(deps.get_current_active_user)
):
    cart_key = get_cart_key(current_user.id)
    redis_client.delete(cart_key)
    return {"message": "Cart cleared"}
