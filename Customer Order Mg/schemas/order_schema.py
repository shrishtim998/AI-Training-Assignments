from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
class OrderCreate(BaseModel):
    order_reference: str = Field(min_length=2, max_length=150)
    order_amount: Decimal
    payment_method: str
    customer_id: int
    status: str = "Active"

class OrderUpdate(BaseModel):
    order_reference: str
    order_amount: Decimal
    payment_method: str
    customer_id: int
    status: str

class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    order_id: int
    order_reference: str
    order_amount: Decimal
    payment_method: str
    customer_id: int
    status: str
