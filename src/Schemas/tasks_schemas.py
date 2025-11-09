from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
from typing import Optional


class Status(str, Enum):
    PENDING = "pending"
    ON_HOLD = "onHold"
    IN_PROGRESS = "isProgress"
    UNDER_REVIEW = "underReview"
    COMPLETE = "complete"

class TasksBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=140)
    description: str = Field(..., min_length=1)
    status: Status = Field(default=Status.PENDING)


class TasksCreate(TasksBase):
    project_id: int


class TasksUpdate(BaseModel):
    name: str = Field(..., min_length=1, max_length=140)
    description: str = Field(..., min_length=1)


class TasksUpdatePatch(BaseModel):
    status: Optional[Status] = None

class TasksResponse(TasksBase):
    id: int
    project_id: int
    created_at: datetime

    class Config:
        from_attributes = True

