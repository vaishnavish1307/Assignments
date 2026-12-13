from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from . import crud, models, schemas
from .database import Base, engine, get_db

# Creates the table if it does not exist. The database itself must exist first.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Construction Project Management System",
    description="REST API to manage construction projects, budgets and progress using MySQL.",
    version="1.0.0",
)


@app.get("/")
def home():
    return {"message": "Construction Project Management System API is running"}


@app.post(
    "/projects",
    response_model=schemas.ProjectResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_project(db, project)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not create project")


@app.get("/projects", response_model=list[schemas.ProjectResponse])
def get_all_projects(db: Session = Depends(get_db)):
    return crud.get_all_projects(db)


# Keep this static route before /projects/{project_id}.
@app.get("/projects/incomplete", response_model=list[schemas.ProjectResponse])
def get_incomplete_projects(db: Session = Depends(get_db)):
    return crud.get_incomplete_projects(db)


@app.get("/projects/{project_id}", response_model=schemas.ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    project = crud.get_project_by_id(db, project_id)
    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    return project


@app.put("/projects/{project_id}", response_model=schemas.ProjectResponse)
def update_project(
    project_id: int,
    project: schemas.ProjectUpdate,
    db: Session = Depends(get_db),
):
    try:
        updated = crud.update_project(db, project_id, project)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not update project")

    if updated is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    return updated


@app.delete("/projects/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    try:
        deleted = crud.delete_project(db, project_id)
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Could not delete project")

    if deleted is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    return {
        "message": "Project deleted successfully",
        "project_id": project_id,
    }
