from fastapi import FastAPI
from .core.config import settings
from .db.database import engine, Base
from .db import models # Import models to ensure they' registered

#--- Initial Configuration ---
# Adding the title and version is API documentation good practice (OpenAPI)

app = FastAPI(
    title="FilaLink API",
    version="0.1.0",
    description="Appointments and Virtual Lines Management Web App"
)

@app.get("/", tags=["Root"])
def read_root():
    """Testing Endpoint to check API functionality"""
    return{"message": "Welcome to FilaLink! API is working."}

#Note: Later we're adding API Routers (Auth, Appointments, Business)
#Example: app.include_router(auth_router)

if __name__ == "__main__":
    import uvicorn
    #Host '0.0.0.0' allows access from other devices in my network
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

