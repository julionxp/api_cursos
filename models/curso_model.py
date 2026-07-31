from core.configs import settings

from sqlalchemy import Column, Integer, String


# Model conversa com o banco.
# Ele descreve como a tabela deve ser.

class CursoModel(settings.DBBaseModel):
    __tablename__ = 'cursos'
    
    id: int = Column(Integer, primary_key=True, autoincrement=True)
    titulo: str = Column(String(100))
    aulas: int = Column(Integer)
    horas: int = Column(Integer)



# É por isso que, embora Model e Schema tenham campos parecidos (id, titulo, aulas, horas), eles têm responsabilidades completamente diferentes: um representa a estrutura do banco, o outro representa os dados que entram e saem da API.
