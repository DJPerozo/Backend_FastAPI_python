from sqlalchemy import Integer, Column, String, DateTime, Enum, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from Config.db import Base
import enum


class ROLE(str, enum.Enum):
    ADMIN = 'admin'
    USER = 'user'

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(Enum(ROLE), default=ROLE.USER)
    is_active = Column(Boolean, default=True)
    create_at = Column(DateTime, default=datetime.now)

    projects = relationship('Project', back_populates='user', cascade='all, delete-orphan', lazy='joined')
    tasks = relationship('Tasks', back_populates='user', cascade="all, delete-orphan", lazy='joined')