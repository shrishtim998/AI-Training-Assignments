from fastapi import FastAPI, HTTPException, status
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
import models
import schemas
import services

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Construction Project Management System",
    description="API for managing construction projects",
    version="1.0"
)

# Create a new project
@app.post(
    "/projects",
    response_model=schemas.ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_project(project: schemas.ProjectCreate):
    db = SessionLocal()

    try:
        new_project = services.create_project(db, project)
        return new_project

    finally:
        db.close()


# Retrieve all projects
@app.get(
    "/projects",
    response_model=list[schemas.ProjectResponse]
)
def get_all_projects():
    db = SessionLocal()

    try:
        projects = services.get_all_projects(db)
        return projects

    finally:
        db.close()


# Retrieve projects below 50% completion
@app.get(
    "/projects/below-50",
    response_model=list[schemas.ProjectResponse]
)
def get_incomplete_projects():
    db = SessionLocal()

    try:
        projects = services.get_incomplete_projects(db)
        return projects

    finally:
        db.close()


# Retrieve project by ID
@app.get(
    "/projects/{project_id}",
    response_model=schemas.ProjectResponse
)
def get_project(project_id: int):
    db = SessionLocal()

    try:
        project = services.get_project_by_id(db, project_id)

        if project is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return project

    finally:
        db.close()


# Update project information
@app.put(
    "/projects/{project_id}",
    response_model=schemas.ProjectResponse
)
def update_project(
    project_id: int,
    project: schemas.ProjectUpdate
):
    db = SessionLocal()

    try:
        updated_project = services.update_project(
            db,
            project_id,
            project
        )

        if updated_project is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return updated_project

    finally:
        db.close()


# Delete a project
@app.delete("/projects/{project_id}")
def delete_project(project_id: int):
    db = SessionLocal()

    try:
        deleted_project = services.delete_project(db, project_id)

        if deleted_project is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )

        return {
            "message": "Project deleted successfully",
            "project_id": project_id
        }

    finally:
        db.close()

# Home page
@app.get("/")
def home():
    return {
        "message": "Construction Project Management System API is running"
    }
