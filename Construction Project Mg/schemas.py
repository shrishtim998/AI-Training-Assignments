from pydantic import BaseModel, Field, ConfigDict 
class ProjectBase(BaseModel):

    project_name: str = Field( min_length=1)

    location: str = Field(min_length=1)

    project_manager: str = Field(min_length=1)

    budget: float = Field(gt=0)

    completion_percentage: int = Field(
        ge=0,
        le=100
    )


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(ProjectBase):
    pass


class ProjectResponse(ProjectBase):

    project_id: int

    model_config = ConfigDict(from_attributes=True)

