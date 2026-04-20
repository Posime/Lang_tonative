from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    TEMP_STORAGE_PATH: str
  

    class Config:
        env_file = ".env"


settings = Settings()