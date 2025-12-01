from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from ..db.models import UserRole

# --- 1. Schema for Creating a User (Incoming Data Validation) ---
class UserCreate(BaseModel):
    # Enforce basic validation rules
    email = EmailStr = Field(..., description="Unique email address.")
    password = str = Field(..., min_length=8, description="Password (min 8 chars).")
    full_name = str = Field(..., description="User's full name.")
    phone_number = Optional[str] = None

    # Allow the user to specify a role, but default to CLIENT
    role = UserRole = UserRole.CLIENT

    #Specific fields for Business registration
    business_name = Optional[str] = None

# --- 2. Schema for Updating a User ---
# All fields are optional because you might only update one thing
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone_number: Optional[str] = None
    is_active = Optional[bool] = None
    # Generally, password update or Role Change is not allaowed thorugh a simple update

# --- 3. Schema for Reading/Displaying a User (Outgoing Data Format) ---
# This is what the API will return, ensuring safety (no hashed_password!)

class UserInDB(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    phone_number: Optional[str] = None
    role: UserRole
    is_active = bool
    business_name: Optional[str] = None

    #This configuration tells Pydantic to read data even if it's not a dict,
    #specifically from SQLAlchemy ORM objects. This is critical.

    class Config:
        from_attributes = True # Modern equivalent of orm_mode = True