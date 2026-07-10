from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Order
from app.schemas import OrderCreate

router = APIRouter()


@router.get('/')
def list_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


@router.post('/')
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    payload = order.model_dump()
    db_order = Order(
        restaurant_id=payload['restaurant_id'],
        total_amount=payload['total_amount'],
        status='confirmed',
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return {
        'id': db_order.id,
        'restaurant_id': db_order.restaurant_id,
        'total_amount': db_order.total_amount,
        'status': db_order.status,
        'items': payload.get('items', []),
        'customer_name': payload.get('customer_name', 'Guest'),
    }
