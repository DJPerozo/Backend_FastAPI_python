from Config.db import Base
from sqlalchemy import DateTime, String, Integer, ForeignKey, Column, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum


class TasksStatus(str, enum.Enum):
    PENDING = "pending"
    ON_HOLD = "onHold"
    IN_PROGRESS = "isProgress"
    UNDER_REVIEW = "underReview"
    COMPLETE = "complete"


class Tasks(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    description = Column(Text)
    status = Column(Enum(TasksStatus),  default=TasksStatus.PENDING)
    created_at = Column(DateTime,  default=datetime.now)

    #relations
    project_id = Column(Integer, ForeignKey('projects.id', onupdate='CASCADE'), nullable=False )
    project = relationship("Project", back_populates='tasks', lazy='joined')

    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE', onupdate='CASCADE'))
    user = relationship('User', back_populates='tasks', lazy='joined')