from typing import Generator

from sqlalchemy.ext.asyncio import AsyncSession

from core.database import Session


# Guarda dependências reutilizáveis. Nesse caso, get_session() cria uma sessão para a requisição e fecha automaticamente quando ela termina.

async def get_session() -> Generator: # type: ignore
    session: AsyncSession = Session()

    try:
        yield session
    finally:
        await session.close()