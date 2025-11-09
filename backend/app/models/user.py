from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from bson import ObjectId


class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

    @classmethod
    def __modify_schema__(cls, field_schema):
        field_schema.update(type="string")


class UserPreferences(BaseModel):
    budget_range: Optional[dict] = None  # {min: int, max: int}
    travel_style: Optional[List[str]] = []  # ["adventure", "relaxation", "culture", etc.]
    interests: Optional[List[str]] = []  # ["history", "nature", "food", etc.]
    accommodation_type: Optional[str] = None  # "hotel", "hostel", "resort", etc.
    dietary_restrictions: Optional[List[str]] = []


class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str
    preferences: Optional[UserPreferences] = None


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    full_name: Optional[str] = None
    preferences: Optional[UserPreferences] = None


class UserResponse(UserBase):
    id: str
    preferences: Optional[UserPreferences] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        json_encoders = {ObjectId: str}


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

