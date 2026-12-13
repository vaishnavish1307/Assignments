from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from . import crud, models, schemas
from .database import Base, engine, get_db

# The database must exist in MySQL before the API starts.
Base.metadata.create_all(bind=engine)
app = FastAPI(title="IT Support Ticket Management System", version="1.0.0")

@app.get("/")
def home():
    return {"message": "IT Support Ticket Management API is running"}

@app.post("/tickets", response_model=schemas.TicketResponse, status_code=status.HTTP_201_CREATED)
def create_ticket(ticket: schemas.TicketCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_ticket(db, ticket)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not create ticket")

@app.get("/tickets", response_model=list[schemas.TicketResponse])
def get_all_tickets(db: Session = Depends(get_db)):
    return crud.get_all_tickets(db)

# Static route must be declared before /tickets/{ticket_id}.
@app.get("/tickets/high-priority", response_model=list[schemas.TicketResponse])
def get_high_priority_tickets(db: Session = Depends(get_db)):
    return crud.get_high_priority_tickets(db)

@app.get("/tickets/{ticket_id}", response_model=schemas.TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    row = crud.get_ticket_by_id(db, ticket_id)
    if row is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return row

@app.put("/tickets/{ticket_id}", response_model=schemas.TicketResponse)
def update_ticket_status(ticket_id: int, update: schemas.TicketStatusUpdate, db: Session = Depends(get_db)):
    try:
        row = crud.update_ticket_status(db, ticket_id, update)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not update ticket")
    if row is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return row

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    try:
        row = crud.delete_ticket(db, ticket_id)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not delete ticket")
    if row is None:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return {"message": "Support ticket deleted successfully", "ticket_id": ticket_id}
