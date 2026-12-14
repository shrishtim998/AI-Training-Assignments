from pydantic import BaseModel, Field
from typing import Literal, Optional
class TicketCreate(BaseModel):

    employee_name: str
    issue_category: str
    description: str
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Open", "In Progress", "Resolved"] = "Open"

class TicketUpdate(BaseModel):

    status: Literal["Open", "In Progress", "Resolved"]

class TicketResponse(BaseModel):

    ticket_id: int
    employee_name: str
    issue_category: str
    description: str
    priority: str
    status: str

    class Config:
        from_attributes = True
