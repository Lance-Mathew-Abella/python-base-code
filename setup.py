import os
import subprocess
import sys

# ================================
# Project Structure
# ================================
folders = [
    "app",
    "app/api",
    "app/api/v1",
    "app/api/v1/endpoints",
    "app/common",
    "app/config",
    "app/constants",
    "app/database",
    "app/enums",
    "app/models",
    "app/services",
]

# ================================
# Folders that need __init__.py
# ================================
python_packages = [
    "app",
    "app/api",
    "app/api/v1",
    "app/api/v1/endpoints",
    "app/common",
    "app/config",
    "app/constants",
    "app/database",
    "app/enums",
    "app/models",
    "app/services",
]

# ================================
# Base files
# ================================
base_files = [
    "main.py",
    ".env.development",
    ".env.staging",
    ".env.production",
    "requirements.txt",
    "README.md",
]

# =====================================
# Sample files and their content
# =====================================
sample_files = {
# ================================
# Config
# ================================
"app/config/app_settings.py": """\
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
""",

"app/config/database_settings.py": """\
from pydantic_settings import BaseSettings

class DatabaseSettings(BaseSettings):
    DB_HOST: str = ""
    DB_PORT: int = 0
    DB_USER: str = ""
    DB_PASSWORD: str = ""
    DB_NAME: str = ""

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        env_file = ".env"
        case_sensitive = True
""",

"app/config/security_settings.py": """\
from pydantic_settings import BaseSettings

class SecuritySettings(BaseSettings):
    SECRET_KEY: str = ""
    ALGORITHM: str = ""
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 0
    REFRESH_TOKEN_EXPIRE_DAYS: int = 0

    class Config:
        env_file = ".env"
        case_sensitive = True
""",

"app/config/server_settings.py": """\
from pydantic_settings import BaseSettings

class ServerSettings(BaseSettings):
    HOST: str = ""
    PORT: int = 0
    RELOAD: bool = False

    class Config:
        env_file = ".env"
        case_sensitive = True
""",

"app/config/cors_settings.py": """\
from pydantic_settings import BaseSettings

class CORSSettings(BaseSettings):
    ALLOWED_ORIGINS: list = []
    ALLOWED_METHODS: list = []
    ALLOWED_HEADERS: list = []

    class Config:
        env_file = ".env"
        case_sensitive = True
""",

"app/config/logging_settings.py": """\
from pydantic_settings import BaseSettings

class LoggingSettings(BaseSettings):
    LOG_LEVEL: str = ""
    LOG_FILE: str = ""

    class Config:
        env_file = ".env"
        case_sensitive = True
""",

"app/config/__init__.py": """\
from functools import lru_cache
from app.config.app_settings import AppSettings
from app.config.database_settings import DatabaseSettings
from app.config.security_settings import SecuritySettings
from app.config.server_settings import ServerSettings
from app.config.cors_settings import CORSSettings
from app.config.logging_settings import LoggingSettings

class Settings(
    AppSettings,
    DatabaseSettings,
    SecuritySettings,
    ServerSettings,
    CORSSettings,
    LoggingSettings
):
    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
""",

# ================================
# API
# ================================
"app/api/v1/endpoints/sample_endpoint.py": """\
from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def sample_get():
    return {"message": "sample get endpoint"}

@router.post("/")
async def sample_post():
    return {"message": "sample post endpoint"}

@router.put("/{id}")
async def sample_put(id: int):
    return {"message": f"sample put endpoint for id {id}"}

@router.delete("/{id}")
async def sample_delete(id: int):
    return {"message": f"sample delete endpoint for id {id}"}
    """,

# ================================
# Services
# ================================
"app/services/sample_service.py": """\
class SampleService:

    @staticmethod
    async def get_all():
        # TODO: implement get all logic
        pass

    @staticmethod
    async def get_by_id(id: int):
        # TODO: implement get by id logic
        pass

    @staticmethod
    async def create(data: dict):
        # TODO: implement create logic
        pass

    @staticmethod
    async def update(id: int, data: dict):
        # TODO: implement update logic
        pass

    @staticmethod
    async def delete(id: int):
        # TODO: implement delete logic
        pass
""",

# ================================
# Models
# ================================
"app/models/sample_model.py": """\
from sqlalchemy import Column, Integer, String
from app.database.connection import Base

class SampleModel(Base):
    __tablename__ = "sample"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
""",

# ================================
# Constants
# ================================
"app/constants/sample_constants.py": """\
# Sample Constants

SAMPLE_CONSTANT = ""
SAMPLE_INT_CONSTANT = 0
SAMPLE_LIST_CONSTANT = []
SAMPLE_DICT_CONSTANT = {}
""",

# ================================
# Enums
# ================================
"app/enums/sample_enum.py": """\
from enum import Enum

class SampleEnum(Enum):
    OPTION_ONE = "option_one"
    OPTION_TWO = "option_two"
    OPTION_THREE = "option_three"
""",

# ================================
# Common
# ================================
"app/common/sample_helper.py": """\
# Sample Helper Functions

def sample_helper(data):
    # TODO: implement helper logic
    pass

def sample_formatter(data):
    # TODO: implement formatter logic
    pass
""",

"app/common/sample_exception.py": """\
# Sample Custom Exceptions

class SampleException(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)

class SampleNotFoundException(Exception):
    def __init__(self, id: int):
        self.message = f"Sample with id {id} not found"
        super().__init__(self.message)
""",

# ================================
# Database
# ================================
"app/database/connection.py": """\
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config.database_settings import DatabaseSettings

db_settings = DatabaseSettings()

engine = create_engine(db_settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
""",
}

def create_structure():
    print("\n📁 Creating project structure...")

    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder, exist_ok=True)
            print(f"\n✅ Created folder: {folder}")
        else:
            print(f"\nℹ️  Already exists: {folder}")

def create_init_files():
    print("\n📄 Creating __init__.py files...")

    for folder in python_packages:
        init_file = os.path.join(folder, "__init__.py")
        if not os.path.exists(init_file):
            open(init_file, "w").close()
            print(f"\n✅ Created file: {init_file}")
        else:
            print(f"\nℹ️  Already exists: {init_file}")

def create_base_files():
    print("\n📄 Creating base files...")

    for file in base_files:
        if not os.path.exists(file):
            open(file, "w").close()
            print(f"\n✅ Created: {file}")
        else:
            print(f"\nℹ️  Already exists: {file}")

def create_sample_files():
    print("\n⚙️  Creating sample files...")

    for file, content in sample_files.items():
        if not os.path.exists(file):
            with open(file, "w") as f:
                f.write(content)
            print(f"\n✅ Created: {file}")
        else:
            print(f"\nℹ️  Already exists: {file}")

def create_virtual_environment():
    print("\n🔮 Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", "venv"])
    print("\n✅ Created: venv")

def create_gitignore():
    print("\n📄 Creating .gitignore...")
    
    gitignore_content = """
        # Virtual Environment
        venv/
        env/
        .venv/

        # Python
        __pycache__/
        *.pyc
        *.pyo
        *.pyd
        *.egg-info/
        dist/
        build/

        # Environment Variables
        .env

        # Logs
        logs/
        *.log

        # Database
        *.db
        *.sqlite3

        # IDE/Editor
        .vscode/
        .idea/
        *.swp
        *.swo

        # OS
        .DS_Store
        Thumbs.db

        # Testing
        .coverage
        htmlcov/
        .pytest_cache/

        # Distribution
        *.egg
        *.whl
    """

    if not os.path.exists(".gitignore"):
        with open(".gitignore", "w") as f:
            f.write(gitignore_content)
        print("\n✅ Created: .gitignore")
    else:
        print("\nℹ️  Already exists, skipping: .gitignore")

def show_activate_command():
    print("\n✅ Setup Complete!")
    print("\n🚀 Activate your virtual environment:")

    if sys.platform == "win32":
        print("  Windows (CMD):")
        print("  > venv\\Scripts\\activate")
        print("\n  Windows (PowerShell):")
        print("  > venv\\Scripts\\Activate.ps1")
    else:
        print("  Mac/Linux:")
        print("  $ source venv/bin/activate")

    print("\n🔽 Install dependencies:")
    print("  > pip install -r requirements.txt")

# ================================
# Run Setup
# ================================
if __name__ == "__main__":
    create_structure()
    create_init_files()
    create_base_files()
    create_sample_files()
    create_virtual_environment()
    create_gitignore()
    show_activate_command()