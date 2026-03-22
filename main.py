from fastapi import FastAPI
import models
from database import engine
from routers import articles

# Création des tables dans la base de données
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Blog - INF222",
    description="Une API Backend pour gérer un blog simple avec documentation Swagger.",
    version="1.0.0"
)

# Inclusion des routes
app.include_router(articles.router)

@app.get("/")
def root():
    return {"message": "Blog API INF222. Allez sur /docs pour la documentation Swagger."}
