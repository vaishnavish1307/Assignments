from pydantic import BaseModel, Field
from typing import Literal
 
 
class EmployeeLeaveCreate(BaseModel):
    EmployeeName: str
    LeaveDays: int = Field(ge=1, le=30)
    LeaveReason: str
    ApprovalStatus: Literal[
        "Pending", "Approved", "Rejected"
    ] = "Pending"
 
 
class EmployeeLeaveResponse(BaseModel):
    id: int
    employee_name: str
    leave_days: int
    reason: str
    approval_status: str
 
    class Config:
        from_attributes = True