from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class LeaveCreate(BaseModel):
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int = Field(ge=1, le=30)


class LeaveUpdate(BaseModel):
    approval_status: Literal["Pending", "Approved", "Rejected"]


class LeaveResponse(BaseModel):
    leave_id: int
    employee_name: str
    department: str
    leave_type: str
    number_of_days: int
    approval_status: str

    model_config = ConfigDict(from_attributes=True)


