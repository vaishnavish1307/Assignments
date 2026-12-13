from pydantic import BaseModel, ConfigDict, Field


class ProjectCreate(BaseModel):
    project_name: str = Field(min_length=1, max_length=150)
    location: str = Field(min_length=1, max_length=150)
    project_manager: str = Field(min_length=1, max_length=150)
    budget: float = Field(gt=0)
    completion_percentage: int = Field(ge=0, le=100)


# PUT replaces all editable project information, so all fields are required.
class ProjectUpdate(ProjectCreate):
    pass


class ProjectResponse(BaseModel):
    project_id: int
    project_name: str
    location: str
    project_manager: str
    budget: float
    completion_percentage: int

    model_config = ConfigDict(from_attributes=True)
