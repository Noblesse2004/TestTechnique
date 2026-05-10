from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


class RegistrationCreate(BaseModel):
    firstName: str = Field(..., min_length=1)
    lastName: str = Field(..., min_length=1)
    email: EmailStr


class RegistrationResponse(BaseModel):
    id: str
    eventId: str
    firstName: str
    lastName: str
    email: str
    registeredAt: datetime
