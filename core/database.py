from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.ext.asyncio import AsyncSession

from core.configs import settings


# Cria a conexão com o banco (Engine) e configura a fábrica de sessões (Session) para fazer operações no banco de forma assíncrona.


# → sabe como chegar no banco
engine: AsyncEngine = create_async_engine(settings.DB_URL)   


# → cria "conversas" com o banco para fazer operações
Session: AsyncSession = sessionmaker(
    autocommit=False,            # Não confirma automaticamente alterações no banco.
    autoflush=False,             # controla quando o SQLAlchemy manda alterações pendentes para o banco.
    expire_on_commit=False,      # mantém os dados carregados.
    class_=AsyncSession,         # sessões assíncronas.
    bind=engine                  # Liga a sessão ao engine
)                                