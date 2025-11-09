from sqlalchemy import Column, String, Integer, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from Config.db import Base


class Project(Base):
    __tablename__ = 'projects'

    id = Column(Integer, primary_key=True, index=True)
    projectName= Column(String(150), nullable=False)
    clientName = Column(String(150), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default = datetime.now)

    #relations
    tasks = relationship("Tasks", back_populates="project", cascade="all, delete-orphan", lazy="joined")

    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE', onupdate='CASCADE'), nullable=False)
    user = relationship('User', back_populates='projects', lazy='joined')
    

