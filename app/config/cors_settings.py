from pydantic_settings import BaseSettings

class CORSSettings(BaseSettings):
    ALLOWED_ORIGINS: list = []
    ALLOWED_METHODS: list = []
    ALLOWED_HEADERS: list = []

    class Config:
        env_file = ".env"
        case_sensitive = True
