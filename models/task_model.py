from pydantic import BaseModel
from typing import Optional


class Task(BaseModel):
    id: int = 0
    title: str
    description: str
    status: str