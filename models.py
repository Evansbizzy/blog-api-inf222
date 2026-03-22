from sqlalchemy import Column, Integer, String, Text, Date
from database import Base
import datetime

class Article(Base):
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String, index=True, nullable=False)
    contenu = Column(Text, nullable=False)
    auteur = Column(String, nullable=False)
    date = Column(Date, default=datetime.date.today)
    categorie = Column(String, index=True)
    tags = Column(String)
