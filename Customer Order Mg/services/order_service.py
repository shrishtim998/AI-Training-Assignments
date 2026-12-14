from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.order_model import Order
from models.customer_model import Customer
from schemas.order_schema import OrderCreate, OrderUpdate

def create_order(db: Session, order: OrderCreate):
    customer = db.query(Customer).filter(
        Customer.customer_id == order.customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    if customer.status != "Active":
        raise HTTPException(status_code=400, detail="Customer is inactive")

    if order.order_amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    if order.payment_method not in ["Card", "UPI"]:
        raise HTTPException(status_code=400, detail="Invalid payment method")

    new_order = Order(
        order_reference=order.order_reference,
        order_amount=order.order_amount,
        payment_method=order.payment_method,
        customer_id=order.customer_id,
        status=order.status
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order

# Get All Orders
def get_orders(db: Session):
    return db.query(Order).all()

# Get Order by ID
def get_order(db: Session, order_id: int):
    order = db.query(Order).filter(
        Order.order_id == order_id
    ).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order

# Update Order
def update_order(db: Session, order_id: int, order: OrderUpdate):
    existing = get_order(db, order_id)

    customer = db.query(Customer).filter(
        Customer.customer_id == order.customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    if customer.status != "Active":
        raise HTTPException(status_code=400, detail="Customer is inactive")

    if order.order_amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")

    if order.payment_method not in ["Card", "UPI"]:
        raise HTTPException(status_code=400, detail="Invalid payment method")

    existing.order_reference = order.order_reference
    existing.order_amount = order.order_amount
    existing.payment_method = order.payment_method
    existing.customer_id = order.customer_id
    existing.status = order.status

    db.commit()
    db.refresh(existing)

    return existing

# Delete Order
def delete_order(db: Session, order_id: int):
    order = get_order(db, order_id)

    db.delete(order)
    db.commit()

    return {"message": "Order deleted successfully"}

# Search Orders by Amount
def search_orders(db: Session, min_amount: float, max_amount: float):
    if min_amount > max_amount:
        raise HTTPException(status_code=400, detail="Invalid amount range")

    return db.query(Order).filter(
        Order.order_amount >= min_amount,
        Order.order_amount <= max_amount
    ).all()

# Filter Orders by Customer and Status
def filter_orders(db: Session, customer_id: int, status: str):
    if status not in ["Active", "Inactive"]:
        raise HTTPException(status_code=400, detail="Invalid status")

    return db.query(Order).filter(
        Order.customer_id == customer_id,
        Order.status == status
    ).all()

# Get Top Orders
def get_top_orders(db: Session, limit: int):
    if limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Limit must be between 1 and 100")

    return db.query(Order).order_by(
        Order.order_amount.desc(),
        Order.order_id.asc()
    ).limit(limit).all()

