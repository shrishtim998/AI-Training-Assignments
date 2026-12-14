from pydantic import BaseModel, Field, ConfigDict
class CustomerCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    description: str | None = None
    status: str = "Active"

class CustomerUpdate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    description: str 
    status: str

class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    customer_id: int
    customer_name: str
    description: str
    status: str
