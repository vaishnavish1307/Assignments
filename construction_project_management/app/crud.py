from sqlalchemy.orm import Session
from . import models, schemas


def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.ConstructionProject(**project.model_dump())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def get_all_projects(db: Session):
    return (
        db.query(models.ConstructionProject)
        .order_by(models.ConstructionProject.project_id)
        .all()
    )


def get_project_by_id(db: Session, project_id: int):
    return (
        db.query(models.ConstructionProject)
        .filter(models.ConstructionProject.project_id == project_id)
        .first()
    )


def update_project(db: Session, project_id: int, project: schemas.ProjectUpdate):
    db_project = get_project_by_id(db, project_id)
    if db_project is None:
        return None

    for field, value in project.model_dump().items():
        setattr(db_project, field, value)

    db.commit()
    db.refresh(db_project)
    return db_project


def delete_project(db: Session, project_id: int):
    db_project = get_project_by_id(db, project_id)
    if db_project is None:
        return None

    db.delete(db_project)
    db.commit()
    return db_project


def get_incomplete_projects(db: Session):
    return (
        db.query(models.ConstructionProject)
        .filter(models.ConstructionProject.completion_percentage < 50)
        .order_by(models.ConstructionProject.project_id)
        .all()
    )
