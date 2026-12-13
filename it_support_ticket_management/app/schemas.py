from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

Priority = Literal["Low", "Medium", "High"]
TicketStatus = Literal["Open", "In Progress", "Resolved"]

class TicketCreate(BaseModel):
    employee_name: str = Field(min_length=1, max_length=150)
    issue_category: str = Field(min_length=1, max_length=100)
    description: str = Field(min_length=1, max_length=1000)
    priority: Priority
    status: TicketStatus

class TicketStatusUpdate(BaseModel):
    status: TicketStatus

class TicketResponse(BaseModel):
    ticket_id: int
    employee_name: str
    issue_category: str
    description: str
    priority: Priority
    status: TicketStatus
    model_config = ConfigDict(from_attributes=True)
