from sqlalchemy import Column, Integer, String, Float
from database import Base
class ConstructionProject(Base):

    __tablename__ = "construction_projects"

    project_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    project_name = Column(
        String(150),
        nullable=False
    )

    location = Column(
        String(150),
        nullable=False
    )

    project_manager = Column(
        String(100),
        nullable=False
    )

    budget = Column(
        Float,
        nullable=False
    )

    completion_percentage = Column(
        Integer,
        nullable=False
    )
