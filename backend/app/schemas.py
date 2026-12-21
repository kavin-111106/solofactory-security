
from pydantic import BaseModel
from typing import List


class WorkerCreate(BaseModel):
    worker_id: str
    name: str
    role: str
    password: str
    permissions: List[str] = []


class WorkerResponse(BaseModel):
    id: int
    worker_id: str
    name: str
    role: str
    permissions: List[str]
    is_active: bool

    class Config:
        from_attributes = True
