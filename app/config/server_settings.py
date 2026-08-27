from pydantic_settings import BaseSettings

class ServerSettings(BaseSettings):
    HOST: str = ""
    PORT: int = 0
    RELOAD: bool = False

    class Config:
        env_file = ".env"
        case_sensitive = True
