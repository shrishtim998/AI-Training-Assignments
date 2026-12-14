from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.customer_model import Customer
from models.order_model import Order
from schemas.customer_schema import CustomerCreate, CustomerUpdate

def create_customer(db: Session, customer: CustomerCreate):
    existing = db.query(Customer).filter(
        Customer.customer_name == customer.customer_name
    ).first()

    if existing:
        raise HTTPException(status_code=409, detail="Customer already exists")

    new_customer = Customer(
        customer_name=customer.customer_name,
        description=customer.description,
        status=customer.status
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer

# Get All Customers
def get_customers(db: Session):
    return db.query(Customer).all()

# Get Customer by ID
def get_customer(db: Session, customer_id: int):
    customer = db.query(Customer).filter(
        Customer.customer_id == customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer

# Update Customer
def update_customer(db: Session, customer_id: int, customer: CustomerUpdate):
    existing = get_customer(db, customer_id)

    duplicate = db.query(Customer).filter(
        Customer.customer_name == customer.customer_name,
        Customer.customer_id != customer_id
    ).first()

    if duplicate:
        raise HTTPException(status_code=409, detail="Customer name already exists")

    existing.customer_name = customer.customer_name
    existing.description = customer.description
    existing.status = customer.status

    db.commit()
    db.refresh(existing)

    return existing

# Delete Customer
def delete_customer(db: Session, customer_id: int):
    customer = get_customer(db, customer_id)

    if customer.orders:
        raise HTTPException(status_code=409, detail="Customer has orders")

    db.delete(customer)
    db.commit()

    return {"message": "Customer deleted successfully"}

# Customer Order Summary
def customer_summary(db: Session, customer_id: int):
    customer = get_customer(db, customer_id)

    orders = db.query(Order).filter(
        Order.customer_id == customer_id
    ).all()

    amounts = [order.order_amount for order in orders]

    if len(amounts) == 0:
        return {
            "customer_id": customer.customer_id,
            "count": 0,
            "total": 0,
            "average": None,
            "minimum": None,
            "maximum": None
        }

    return {
        "customer_id": customer.customer_id,
        "count": len(amounts),
        "total": sum(amounts),
        "average": float(sum(amounts) / len(amounts)),
        "minimum": min(amounts),
        "maximum": max(amounts)
    }
