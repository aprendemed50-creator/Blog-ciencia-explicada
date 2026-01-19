from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class PostCreate(BaseModel):
    titulo: str
    conteudo: str
    categoria: Optional[str] = None

class PostResponse(PostCreate):
    id: int
    data_publicacao: datetime

    class Config:
        from_attributes = True
