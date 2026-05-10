from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class EventCreate(BaseModel):
    title: str = Field(..., max_length=100)
    description: Optional[str] = None
    date: datetime
    location: str = Field(..., min_length=1)
    capacity: int = Field(..., gt=0)


class EventUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    date: Optional[datetime] = None
    location: Optional[str] = Field(None, min_length=1)
    capacity: Optional[int] = Field(None, gt=0)


class EventResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    date: datetime
    location: str
    capacity: int
    createdAt: datetime
