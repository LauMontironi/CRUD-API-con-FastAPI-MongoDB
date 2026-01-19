from pydantic import BaseModel
from typing import List
from typing import Optional
from datetime import datetime


class Card(BaseModel):
    id: str
    title: str
    description: str
    status: str
    labels: List[str]
    owner_id: str
    created_at: datetime
    updated_at: datetime

class CardCreate(BaseModel):
    title: str
    description: str
    status: str
    labels: List[str]
    owner_id: str

class CardUpdate(BaseModel):
    title: str
    description: str
    status: str
    labels: List[str]
    owner_id: str
