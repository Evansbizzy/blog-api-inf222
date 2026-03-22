from sqlalchemy.orm import Session
import models, schemas

def get_article(db: Session, article_id: int):
    return db.query(models.Article).filter(models.Article.id == article_id).first()

def get_articles(db: Session, categorie: str = None, auteur: str = None, date_str: str = None):
    query = db.query(models.Article)
    if categorie:
        query = query.filter(models.Article.categorie == categorie)
    if auteur:
        query = query.filter(models.Article.auteur == auteur)
    # Pour la date, on simplifie la recherche exacte
    if date_str:
        query = query.filter(models.Article.date == date_str)
    return query.all()

def create_article(db: Session, article: schemas.ArticleCreate):
    db_article = models.Article(**article.dict())
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

def update_article(db: Session, article_id: int, article_update: schemas.ArticleUpdate):
    db_article = get_article(db, article_id)
    if db_article:
        update_data = article_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_article, key, value)
        db.commit()
        db.refresh(db_article)
    return db_article

def delete_article(db: Session, article_id: int):
    db_article = get_article(db, article_id)
    if db_article:
        db.delete(db_article)
        db.commit()
    return db_article

def search_articles(db: Session, query: str):
    return db.query(models.Article).filter(
        models.Article.titre.contains(query) | models.Article.contenu.contains(query)
    ).all()
