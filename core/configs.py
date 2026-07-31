from typing import Any

from pydantic_settings import BaseSettings
from sqlalchemy.orm import declarative_base

import os
from dotenv import load_dotenv


# Guarda as configurações da aplicação (prefixo da API, URL do banco, etc.) e cria o DBBaseModel, que é a classe base para todos os modelos (tabelas) do SQLAlchemy.

class Settings(BaseSettings):
    API_V1_STR: str = '/api/v1'
    DB_URL: str
    DBBaseModel: Any = declarative_base()

    class Config:
        case_sensitive = True
        env_file=".env"
        extra="ignore"


settings = Settings()