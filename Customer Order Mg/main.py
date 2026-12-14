from fastapi import FastAPI
from sqlalchemy.orm import Session
from config.database import Base, engine, SessionLocal
from config.logger import logger
from models.customer_model import Customer
from models.order_model import Order
from schemas.customer_schema import CustomerCreate, CustomerUpdate, CustomerResponse
from schemas.order_schema import OrderCreate, OrderUpdate, OrderResponse
from services import customer_service
from services import order_service
Base.metadata.create_all(bind=engine)
app = FastAPI(
     title="Customer Order Management System"
)
#  Create Customer
@app.post("/customers", response_model=CustomerResponse, status_code=201)
def create_customer(customer: CustomerCreate):
    db = SessionLocal()
    try:
        return customer_service.create_customer(db, customer)
    finally:
        db.close()

#  Get All Customers
@app.get("/customers", response_model=list[CustomerResponse])
def get_customers():
    db = SessionLocal()
    try:
        return customer_service.get_customers(db)
    finally:
        db.close()

#  Get Customer by ID with Orders
@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    db = SessionLocal()
    try:
        customer = customer_service.get_customer(db, customer_id)

        return {
            "customer_id": customer.customer_id,
            "customer_name": customer.customer_name,
            "description": customer.description,
            "status": customer.status,
            "orders": customer.orders
        }
    finally:
        db.close()

#  Update Customer
@app.put("/customers/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: int, customer: CustomerUpdate):
    db = SessionLocal()
    try:
        return customer_service.update_customer(db, customer_id, customer)
    finally:
        db.close()

#  Delete Customer
@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):
    db = SessionLocal()
    try:
        return customer_service.delete_customer(db, customer_id)
    finally:
        db.close()

#  Customer Order Summary
@app.get("/customers/{customer_id}/summary")
def customer_summary(customer_id: int):
    db = SessionLocal()
    try:
        return customer_service.customer_summary(db, customer_id)
    finally:
        db.close()

#  Create Order
@app.post("/orders", response_model=OrderResponse, status_code=201)
def create_order(order: OrderCreate):
    db = SessionLocal()
    try:
        return order_service.create_order(db, order)
    finally:
        db.close()

#  Get All Orders
@app.get("/orders", response_model=list[OrderResponse])
def get_orders():
    db = SessionLocal()
    try:
        return order_service.get_orders(db)
    finally:
        db.close()

#  Search Orders by Amount
@app.get("/orders/search", response_model=list[OrderResponse])
def search_orders(min_amount: float, max_amount: float):
    db = SessionLocal()
    try:
        return order_service.search_orders(db, min_amount, max_amount)
    finally:
        db.close()

#  Filter Orders by Customer and Status
@app.get("/orders/filter", response_model=list[OrderResponse])
def filter_orders(customer_id: int, status: str):
    db = SessionLocal()
    try:
        return order_service.filter_orders(db, customer_id, status)
    finally:
        db.close()

#  Get Top Orders
@app.get("/orders/top", response_model=list[OrderResponse])
def get_top_orders(limit: int = 3):
    db = SessionLocal()
    try:
        return order_service.get_top_orders(db, limit)
    finally:
        db.close()

#  Get Order by ID with Customer Details
@app.get("/orders/{order_id}")
def get_order(order_id: int):
    db = SessionLocal()
    try:
        order = order_service.get_order(db, order_id)

        return {
            "order_id": order.order_id,
            "order_reference": order.order_reference,
            "order_amount": order.order_amount,
            "payment_method": order.payment_method,
            "customer_id": order.customer_id,
            "status": order.status,
            "customer": {
                "customer_id": order.customer.customer_id,
                "customer_name": order.customer.customer_name,
                "description": order.customer.description,
                "status": order.customer.status
            }
        }
    finally:
        db.close()

#  Update Order
@app.put("/orders/{order_id}", response_model=OrderResponse)
def update_order(order_id: int, order: OrderUpdate):
    db = SessionLocal()
    try:
        return order_service.update_order(db, order_id, order)
    finally:
        db.close()

#  Delete Order
@app.delete("/orders/{order_id}")
def delete_order(order_id: int):
    db = SessionLocal()
    try:
        return order_service.delete_order(db, order_id)
    finally:
        db.close()
