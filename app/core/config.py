from pydantic_settings import BaseSettings, SettingsConfigDict

#BaseSettings Enheritance 
class Settings(BaseSettings):
    #Database URL loads from .env file
    DATABASE_URL: str
    SECRET_KEY: str

    #This code instruct Pydantic to load variables from .env file
    model_config = SettingsConfigDict(env_file=".env")

#Creating an unique instance of Settings to use in all application
settings = Settings()