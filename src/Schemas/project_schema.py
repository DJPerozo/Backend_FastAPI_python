from pydantic import BaseModel, Field
from datetime import datetime


class projectBase(BaseModel):
    projectName: str = Field(..., min_length= 1, max_length= 140)
    clientName: str = Field(..., min_length=1, max_length=140)
    description: str = Field(..., min_length=1)


class projectCreate(projectBase):
    pass


class ProjectResponse(projectBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes=True


