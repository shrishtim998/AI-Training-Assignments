from fastapi import FastAPI, HTTPException
import models
import schemas
import services
from database import engine, SessionLocal, Base
Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Astronaut Space Mission Management System"
)
#  Create a new mission
@app.post("/missions", response_model=schemas.MissionResponse)
def create_mission(mission: schemas.MissionCreate):

    db = SessionLocal()

    try:
        result = services.create_mission(db, mission)
        return result

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Error while creating mission"
        )

    finally:
        db.close()

#  Get all missions
@app.get("/missions", response_model=list[schemas.MissionResponse])
def get_all_missions():

    db = SessionLocal()

    try:
        result = services.get_all_missions(db)
        return result

    finally:
        db.close()

#  Get all Active missions
@app.get("/missions/active", response_model=list[schemas.MissionResponse])
def get_active_missions():

    db = SessionLocal()

    try:
        result = services.get_active_missions(db)
        return result

    finally:
        db.close()

#  Get mission by ID
@app.get("/missions/{mission_id}", response_model=schemas.MissionResponse)
def get_mission_by_id(mission_id: int):

    db = SessionLocal()

    try:
        result = services.get_mission_by_id(db, mission_id)

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Mission not found"
            )

        return result

    finally:
        db.close()

#  Update mission
@app.put("/missions/{mission_id}", response_model=schemas.MissionResponse)
def update_mission(mission_id: int, updated_data: schemas.MissionUpdate):

    db = SessionLocal()

    try:
        mission = services.get_mission_by_id(db, mission_id)

        if mission is None:
            raise HTTPException(
                status_code=404,
                detail="Mission not found"
            )

        result = services.update_mission(db, mission, updated_data)
        return result

    finally:
        db.close()

# Delete mission
@app.delete("/missions/{mission_id}")
def delete_mission(mission_id: int):

    db = SessionLocal()

    try:
        mission = services.get_mission_by_id(db, mission_id)

        if mission is None:
            raise HTTPException(
                status_code=404,
                detail="Mission not found"
            )

        services.delete_mission(db, mission)

        return {"message": "Mission deleted successfully"}
    finally:
        db.close()
