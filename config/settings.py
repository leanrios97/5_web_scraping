import os 
from dotenv import load_dotenv
from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field

load_dotenv()

class Settings(BaseSettings): 
    scraper_url: str = Field(env="SCRAPER_URL")

    # Configuración de la base de datos
    db_host: str = Field(default="localhost", env="DB_HOST")
    db_port: int = Field(default=5432, env="DB_PORT")
    db_name: str = Field(default="scraper_db", env="DB_NAME")
    db_user: str = Field(default="postgres", env="DB_USER")
    db_password: str = Field(default="password", env="DB_PASSWORD")

    class Config: 
        env_file = ".env"
        env_file_encoding = "utf-8"

# funcion que actua como Singleton.
@lru_cache(maxsize=1)
def get_setting() -> Settings:
    return Settings()

# En caso de necesitar el dict de la db 
def get_db_config() -> dict:
    s = get_setting()

    return {
        "host": s.db_host,
        "port": str(s.db_port), 
        "database": s.db_name,
        "user": s.db_user,
        "password": str(s.db_password)
    } 
