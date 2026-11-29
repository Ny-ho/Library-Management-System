from pydantic_settings import BaseSettings,SettingsConfigDict
from sqlmodel import Session, create_engine

class Settings(BaseSettings):
    database_url:str

    model_config=SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

settings=Settings()
engine=create_engine(settings.database_url,pool_pre_ping=True)

def get_session():
    with Session(engine) as session:
        yield session