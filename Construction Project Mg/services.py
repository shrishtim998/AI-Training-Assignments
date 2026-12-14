from sqlalchemy.orm import Session
from models import ConstructionProject
from schemas import ProjectCreate, ProjectUpdate

def create_project(db: Session, project: ProjectCreate):

    new_project = ConstructionProject(
        **project.model_dump()
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project


# Retrieve all projects
def get_all_projects(db: Session):

    return db.query(ConstructionProject).all()


# Retrieve project by ID
def get_project_by_id(db: Session, project_id: int):

    return db.query(ConstructionProject).filter(
        ConstructionProject.project_id == project_id
    ).first()


# Update project information
def update_project(
    db: Session,
    project_id: int,
    project: ProjectUpdate
):

    existing_project = get_project_by_id(db, project_id)

    if existing_project is None:
        return None

    project_data = project.model_dump()

    for key, value in project_data.items():
        setattr(existing_project, key, value)

    db.commit()
    db.refresh(existing_project)

    return existing_project


# Delete a project
def delete_project(db: Session, project_id: int):

    existing_project = get_project_by_id(db, project_id)

    if existing_project is None:
        return None

    db.delete(existing_project)
    db.commit()

    return existing_project


# Retrieve projects below 50% completion
def get_incomplete_projects(db: Session):

    return db.query(ConstructionProject).filter(
        ConstructionProject.completion_percentage < 50
    ).all()
