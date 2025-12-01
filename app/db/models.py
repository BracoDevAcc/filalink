from sqlalchemy import Column, Integer, String, Boolean, Enum
from .database import Base
import enum

# --- 1. Define the Roles Enum ---
# Using a standard Python enum for roles is a great practice
# It prevents typos and makes code safer.
class UserRole(str,enum.Enum):
    CLIENT = "client"
    BUSINESS = "business"
    EMPLOYEE = "employee"

# --- 2. The SQLAlchemy Model ---
# This class defines the structure of the 'users' table
class User(Base):
    __tablename__ = "users"

    # Primary Key - automatically incrementing integer
    id = Column(Integer, primary_key=True, index=True)

    # Core identification
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    phone_number = Column(String)

    #Business-specific fields (only for BUSINESS role)
    business_name = Column(String)

    #Role and Status
    #Use the Enum we defined above
    role = Column(Enum(UserRole), default=UserRole.CLIENT, nullable=False)
    is_active = Column(Boolean, default=True)

    #Note: Will add relationship (e.g., Business to Services) later

    def __repr__(self):
        return f"<User(email='{self.email}', role='{self.role}')>"