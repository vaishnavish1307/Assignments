from sqlalchemy.orm import Session
from fastapi import HTTPException
import models
import schemas
 
 
# CREATE
def create_leave(db: Session, leave: schemas.EmployeeLeaveCreate):
    db_leave = models.EmployeeLeave(**leave.model_dump())
 
    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)
 
    return db_leave
 
 
# READ ALL
def get_all_leaves(db: Session):
    return db.query(models.EmployeeLeave).all()
 
 
# READ BY ID
def get_leave_by_id(db: Session, leave_id: int):
    leave = db.query(models.EmployeeLeave).filter(
        models.EmployeeLeave.id == leave_id
    ).first()
 
    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )
 
    return leave
 
 
# UPDATE
def update_leave(
    db: Session,
    leave_id: int,
    leave_data: schemas.EmployeeLeaveCreate
):
    leave = get_leave_by_id(db, leave_id)
 
    for key, value in leave_data.model_dump().items():
        setattr(leave, key, value)
 
    db.commit()
    db.refresh(leave)
 
    return leave
 
 
# DELETE
def delete_leave(db: Session, leave_id: int):
    leave = get_leave_by_id(db, leave_id)
 
    db.delete(leave)
    db.commit()
 
    return {"message": "Leave request deleted successfully"}
 
 
# GET PENDING LEAVES
def get_pending_leaves(db: Session):
    return db.query(models.EmployeeLeave).filter(
        models.EmployeeLeave.approval_status == "Pending"
    ).all()