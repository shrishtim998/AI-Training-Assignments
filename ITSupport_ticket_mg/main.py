from fastapi import FastAPI, HTTPException
import model
import schema
import services
from database import engine, SessionLocal, Base
app = FastAPI(
    title="IT Support Ticket Management System",
    description="API to manage IT support tickets",
    version="1.0.0"
)
# Create database tables
Base.metadata.create_all(bind=engine)

#  new ticket
@app.post("/tickets", response_model=schema.TicketResponse)
def CreateTicket(ticket: schema.TicketCreate):

    db = SessionLocal()

    try:
        new_ticket = services.create_ticket(db, ticket)
        return new_ticket

    finally:
        db.close()

#  Get all tickets
@app.get("/tickets", response_model=list[schema.TicketResponse])
def GetAllTickets():

    db = SessionLocal()

    try:
        tickets = services.get_all_tickets(db)
        return tickets

    finally:
        db.close()
        
# Get all High priority tickets
@app.get("/tickets/high-priority", response_model=list[schema.TicketResponse])
def GetHighPriorityTickets():

    db = SessionLocal()

    try:
        tickets = services.get_high_priority_tickets(db)
        return tickets

    finally:
        db.close()

# Get ticket by ID
@app.get("/tickets/{ticket_id}", response_model=schema.TicketResponse)
def GetTicket(ticket_id: int):

    db = SessionLocal()

    try:
        ticket = services.get_ticket_by_id(db, ticket_id)

        if ticket is None:
            raise HTTPException(status_code=404, detail="Ticket not found")

        return ticket

    finally:
        db.close()

# Update ticket status
@app.put("/tickets/{ticket_id}", response_model=schema.TicketResponse)
def UpdateTicket(ticket_id: int, ticket_data: schema.TicketUpdate):

    db = SessionLocal()

    try:
        ticket = services.update_ticket(db, ticket_id, ticket_data)

        if ticket is None:
            raise HTTPException(status_code=404, detail="Ticket not found")

        return ticket

    finally:
        db.close()

# Delete a ticket
@app.delete("/tickets/{ticket_id}")
def DeleteTicket(ticket_id: int):

    db = SessionLocal()

    try:
        result = services.delete_ticket(db, ticket_id)

        if not result:
            raise HTTPException(status_code=404, detail="Ticket not found")

        return {"message": "Ticket deleted successfully"}

    finally:
        db.close()

# Get all High priority tickets
@app.get("/tickets/high-priority", response_model=list[schema.TicketResponse])
def GetHighPriorityTickets():

    db = SessionLocal()

    try:
        tickets = services.get_high_priority_tickets(db)
        return tickets

    finally:
        db.close()
