from sqlalchemy.orm import Session
from . import models, schemas

def create_ticket(db: Session, ticket: schemas.TicketCreate):
    row = models.SupportTicket(**ticket.model_dump())
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

def get_all_tickets(db: Session):
    return db.query(models.SupportTicket).order_by(models.SupportTicket.ticket_id).all()

def get_ticket_by_id(db: Session, ticket_id: int):
    return db.query(models.SupportTicket).filter(models.SupportTicket.ticket_id == ticket_id).first()

def update_ticket_status(db: Session, ticket_id: int, update: schemas.TicketStatusUpdate):
    row = get_ticket_by_id(db, ticket_id)
    if row is None:
        return None
    row.status = update.status
    db.commit()
    db.refresh(row)
    return row

def delete_ticket(db: Session, ticket_id: int):
    row = get_ticket_by_id(db, ticket_id)
    if row is None:
        return None
    db.delete(row)
    db.commit()
    return row

def get_high_priority_tickets(db: Session):
    return db.query(models.SupportTicket).filter(models.SupportTicket.priority == "High").order_by(models.SupportTicket.ticket_id).all()
