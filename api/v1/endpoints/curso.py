from typing import List

from fastapi import APIRouter, Depends, HTTPException, status, Response

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from models.curso_model import CursoModel
from schemas.curso_schema import CursoSchema
from core.deps import get_session


router = APIRouter()


# POST curso
@router.post('/', status_code=status.HTTP_201_CREATED, response_model=CursoSchema)
async def post_curso(curso: CursoSchema, db: AsyncSession = Depends(get_session)):
    novo_curso = CursoModel(titulo=curso.titulo, aulas=curso.aulas, horas=curso.horas)

    db.add(novo_curso)  # registra o objeto
    await db.commit()   # SQLAlchemy gera INSERT

    # (await) -> Espere essa operação terminar antes de continuar, mas sem bloquear o programa inteiro
    # CursoModel(SQL) -> (response_model) -> CursoSchema(JSON)

    return novo_curso


# GET cursos
@router.get('/', response_model=List[CursoSchema])
async def get_cursos(db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel)  # monta o SELECT
        result = await session.execute(query)  # envia ao banco
        cursos: List[CursoModel] = result.scalars().all()  # Pegue todos os CursoModel encontrados e coloque dentro de uma lista

        return cursos
    

# GET curso
@router.get('/{curso_id}', response_model=CursoSchema, status_code=status.HTTP_200_OK)
async def get_curso(curso_id: int, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel).filter(CursoModel.id == curso_id)  # monta o SELECT e verifica pelo id
        result = await session.execute(query)  # envia ao banco
        curso = result.scalar_one_or_none()  # Retorna um objeto Model (SQL)

        # CursoModel(SQL) -> (response_model) -> CursoSchema(JSON)

        if curso:
            return curso
        else:
            raise HTTPException(detail='Curso não encontrado', status_code=status.HTTP_404_NOT_FOUND)


# PUT curso
@router.put('/{curso_id}', response_model=CursoSchema, status_code=status.HTTP_200_OK)
async def put_curso(curso_id: int, curso: CursoSchema, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel).filter(CursoModel.id == curso_id)  # monta o SELECT e verifica pelo id
        result = await session.execute(query)  # envia ao banco
        curso_up = result.scalar_one_or_none()  # Retorna um objeto Model (Python)

        if curso_up:
            curso_up.titulo = curso.titulo
            curso_up.aulas = curso.aulas
            curso_up.horas = curso.horas

            # Objeto marcado como modificado

            await session.commit()

            # SQLAlchemy gera UPDATE
            # Banco atualiza
            # CursoModel(SQL) -> (response_model) -> CursoSchema(JSON)

            return curso_up
        else:
            raise HTTPException(detail='Curso não encontrado', status_code=status.HTTP_404_NOT_FOUND)
        

# DELETE curso
@router.delete('/{curso_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_curso(curso_id: int, db: AsyncSession = Depends(get_session)):
    async with db as session:
        query = select(CursoModel).filter(CursoModel.id == curso_id)  # monta o SELECT e verifica pelo id
        result = await session.execute(query)  # envia ao banco
        curso_del = result.scalar_one_or_none()  # Retorna um objeto Model (Python)

        if curso_del:
            await session.delete(curso_del)
            await session.commit()

            return Response(status_code=status.HTTP_204_NO_CONTENT)
        else:
            raise HTTPException(detail='Curso não encontrado', status_code=status.HTTP_404_NOT_FOUND)