from pydantic_settings import BaseSettings

class AppSettings(BaseSettings):
    APP_NAME: str = ""
    APP_VERSION: str = ""
    APP_DESCRIPTION: str = ""
    DEBUG: bool = False
    ENVIRONMENT: str = ""

    class Config:
        env_file = ".env"
        case_sensitive = True
