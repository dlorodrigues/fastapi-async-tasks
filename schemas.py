from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskCreate(BaseModel):
    task_type: str
    input_payload: str

class TaskResponse(BaseModel):
    id: str
    task_type: str
    input_payload: str
    status: str
    result: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True