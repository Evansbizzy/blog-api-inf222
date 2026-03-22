from pydantic import BaseModel, Field
from typing import Optional
import datetime

class ArticleBase(BaseModel):
    titre: str = Field(..., min_length=1, description="Le titre ne peut pas être vide")
    contenu: str
    auteur: str = Field(..., min_length=1, description="L'auteur est obligatoire")
    categorie: Optional[str] = None
    tags: Optional[str] = None

class ArticleCreate(ArticleBase):
    date: Optional[datetime.date] = None

class ArticleUpdate(BaseModel):
    titre: Optional[str] = None
    contenu: Optional[str] = None
    categorie: Optional[str] = None
    tags: Optional[str] = None

class ArticleResponse(ArticleBase):
    id: int
    date: datetime.date

    class Config:
        orm_mode = True
