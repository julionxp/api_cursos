from typing import Optional

from pydantic import BaseModel, ConfigDict


# Schema conversa com quem está usando a API.

class CursoSchema(BaseModel):
    id: Optional[int] = None
    titulo: str
    aulas: int
    horas: int

    model_config = ConfigDict(from_attributes=True) 



# É por isso que, embora Model e Schema tenham campos parecidos (id, titulo, aulas, horas), eles têm responsabilidades completamente diferentes: um representa a estrutura do banco, o outro representa os dados que entram e saem da API.