from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
import crud, schemas
from database import get_db

router = APIRouter(
    prefix="/api/articles",
    tags=["Articles"]
)

@router.post("/", response_model=schemas.ArticleResponse, status_code=status.HTTP_201_CREATED)
def create_article(article: schemas.ArticleCreate, db: Session = Depends(get_db)):
    """Créer un article [cite: 44, 46, 102]"""
    return crud.create_article(db=db, article=article)

@router.get("/", response_model=List[schemas.ArticleResponse])
def read_articles(categorie: str = None, auteur: str = None, date: str = None, db: Session = Depends(get_db)):
    """Lire/afficher les articles avec filtres optionnels [cite: 49, 53, 93]"""
    return crud.get_articles(db, categorie=categorie, auteur=auteur, date_str=date)

@router.get("/search", response_model=List[schemas.ArticleResponse])
def search_articles(query: str, db: Session = Depends(get_db)):
    """Rechercher un article par texte [cite: 87, 89]"""
    return crud.search_articles(db, query=query)

@router.get("/{id}", response_model=schemas.ArticleResponse)
def read_article(id: int, db: Session = Depends(get_db)):
    """Lire un article unique via son ID [cite: 55, 57]"""
    db_article = crud.get_article(db, article_id=id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article non trouvé") # 
    return db_article

@router.put("/{id}", response_model=schemas.ArticleResponse)
def update_article(id: int, article: schemas.ArticleUpdate, db: Session = Depends(get_db)):
    """Modifier un article [cite: 59, 60]"""
    db_article = crud.update_article(db, article_id=id, article_update=article)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return db_article

@router.delete("/{id}")
def delete_article(id: int, db: Session = Depends(get_db)):
    """Supprimer un article via son ID [cite: 84, 85]"""
    db_article = crud.delete_article(db, article_id=id)
    if db_article is None:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return {"message": "Article supprimé avec succès"} # [cite: 86]
