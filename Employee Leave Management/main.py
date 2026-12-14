from fastapi import FastAPI, HTTPException
from database import engine, SessionLocal, Base
from schemas import LeaveCreate, LeaveUpdate, LeaveResponse
import services
Base.metadata.create_all(bind=engine)
app = FastAPI(title="Employee Leave Policy Management System")
@app.get("/")
def home():
    return {"message": "Employee Leave Management API is running"}

# Create a new leave application
@app.post("/leaves", response_model=LeaveResponse)
def create_leave(leave: LeaveCreate):

    db = SessionLocal()

    try:
        new_leave = services.create_leave(db, leave)
        return new_leave

    finally:
        db.close()

# Get all leave applications
@app.get("/leaves", response_model=list[LeaveResponse])
def get_all_leaves():

    db = SessionLocal()

    try:
        leaves = services.get_all_leaves(db)
        return leaves

    finally:
        db.close()

# Get all pending leave applications
@app.get("/leaves/pending", response_model=list[LeaveResponse])
def get_pending_leaves():

    db = SessionLocal()

    try:
        leaves = services.get_pending_leaves(db)
        return leaves

    finally:
        db.close()

# Get leave application by ID
@app.get("/leaves/{leave_id}", response_model=LeaveResponse)
def get_leave(leave_id: int):

    db = SessionLocal()

    try:
        leave = services.get_leave_by_id(db, leave_id)

        if leave is None:
            raise HTTPException(
                status_code=404,
                detail="Leave application not found"
            )

        return leave

    finally:
        db.close()

# Update leave approval status
@app.put("/leaves/{leave_id}", response_model=LeaveResponse)
def update_leave(leave_id: int, leave_data: LeaveUpdate):

    db = SessionLocal()

    try:
        updated_leave = services.update_leave(
            db, leave_id, leave_data
        )

        if updated_leave is None:
            raise HTTPException(
                status_code=404,
                detail="Leave application not found"
            )

        return updated_leave

    finally:
        db.close()

# Delete leave application
@app.delete("/leaves/{leave_id}")
def delete_leave(leave_id: int):

    db = SessionLocal()

    try:
        deleted_leave = services.delete_leave(db, leave_id)

        if deleted_leave is None:
            raise HTTPException(
                status_code=404,
                detail="Leave application not found"
            )

        return {
            "message": "Leave application deleted successfully"
        }

    finally:
        db.close()
