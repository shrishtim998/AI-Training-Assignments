from pydantic import BaseModel, Field
from typing import Literal, Optional
class MissionCreate(BaseModel):

    astronaut_name: str
    mission_name: str
    destination: str

    mission_duration: int = Field(gt=0)

    mission_status: Literal["Planned", "Active", "Completed"]

class MissionUpdate(BaseModel):

    astronaut_name: Optional[str] = None
    mission_name: Optional[str] = None
    destination: Optional[str] = None

    mission_duration: Optional[int] = Field(default=None, gt=0)

    mission_status: Optional[
        Literal["Planned", "Active", "Completed"]
    ] = None

class MissionResponse(BaseModel):

    mission_id: int
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int
    mission_status: str

    class Config:
        from_attributes = True
