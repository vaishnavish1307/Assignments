from sqlalchemy import Column, Integer, String
from .database import Base

class SupportTicket(Base):
    __tablename__ = "support_tickets"
    ticket_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    employee_name = Column(String(150), nullable=False)
    issue_category = Column(String(100), nullable=False)
    description = Column(String(1000), nullable=False)
    priority = Column(String(10), nullable=False)
    status = Column(String(20), nullable=False)
