from sqlalchemy import Column, Integer, String
from config.database import Base
 
 
class EmployeeLeave(Base):
    __tablename__ = "Employee_leaves"
 
    EmployeeId = Column(
        Integer,
        primary_key=True, 
        index=True
    )

    EmployeeName = Column(
        String,
        nullable=False
    )

    LeaveDays = Column(
        Integer,
        nullable=False
    )

    LeaveReason = Column(
        String,
        nullable=False
    )

    ApprovalStatus = Column(
        String,
        default="Pending",
        nullable=False
    )