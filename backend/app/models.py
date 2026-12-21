
from sqlalchemy import Column, Integer, String, Boolean, JSON
from .database import Base


class Worker(Base):
    __tablename__ = "workers"

    id = Column(Integer, primary_key=True, index=True)

    worker_id = Column(String, unique=True, index=True, nullable=False)

    name = Column(String, nullable=False)

    role = Column(String, nullable=False)

    hashed_password = Column(String, nullable=False)

    permissions = Column(JSON, default=list)

    is_active = Column(Boolean, default=True)
