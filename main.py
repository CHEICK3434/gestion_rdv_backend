from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import auth_router, client_router, secretaire_router, dg_router, users_router
import app.models.user
import app.models.rendez_vous

# Créer les tables automatiquement
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Gestion des Rendez-vous",
    description="API REST pour la gestion des rendez-vous",
    version="1.0.0"
)

# CORS pour Angular
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclure les routers
app.include_router(auth_router)
app.include_router(client_router)
app.include_router(secretaire_router)
app.include_router(dg_router)
app.include_router(users_router)

@app.get("/")
def root():
    return {"message": "API Gestion RDV opérationnelle"}