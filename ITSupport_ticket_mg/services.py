from sqlalchemy.orm import Session
from model import SupportTicket
from schema import TicketCreate, TicketUpdate

def create_ticket(db: Session, ticket: TicketCreate):

    new_ticket = SupportTicket(
        employee_name=ticket.employee_name,
        issue_category=ticket.issue_category,
        description=ticket.description,
        priority=ticket.priority,
        status=ticket.status
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket
# Get all support tickets
def get_all_tickets(db: Session):

    return db.query(SupportTicket).all()

# Get ticket by ID
def get_ticket_by_id(db: Session, ticket_id: int):

    return db.query(SupportTicket).filter(
        SupportTicket.ticket_id == ticket_id
    ).first()

# Update ticket status
def update_ticket(db: Session, ticket_id: int, ticket_data: TicketUpdate):

    ticket = get_ticket_by_id(db, ticket_id)

    if ticket:
        ticket.status = ticket_data.status

        db.commit()
        db.refresh(ticket)

    return ticket

# Delete a support ticket
def delete_ticket(db: Session, ticket_id: int):

    ticket = get_ticket_by_id(db, ticket_id)

    if ticket:
        db.delete(ticket)
        db.commit()
        return True

    return False


# Get all tickets having High priority
def get_high_priority_tickets(db: Session):

    return db.query(SupportTicket).filter(
        SupportTicket.priority == "High"
    ).all()
