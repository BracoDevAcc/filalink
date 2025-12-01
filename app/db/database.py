from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

#Import the settings we created before
from ..core.config import settings

# 1. Database Engine
#create_engine establishes the connectivity to the database
#connect_args={"check_same_thread": False} is requred for SQLite
#if we use it with FastAPI, as FastAPI handles requests asynchronously

engine = create_engine(
    settings.DATABASE_URL,connect_args={"check_same_thread":False}
)

# 2. Database Session Local
# SessionLocal is a factory to create new Session objects
# Using this to manage our DB transactions
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

# 3. Base Class for Models:
# DeclarativeBase is the base class from which all models will inherit
class Base(DeclarativeBase):
    pass

# 4. Dependency to get a database session
# This function is used by FastAPI's dependency injection system
# to provide a DB session to any endpoint that needs it
def get_db():
    db = SessionLocal()
    try:
        # Yield the session to the calling function (the endpoint)
        yield db
    finally:
        # Ensure the session is closed even if an error occurs
        db.close()