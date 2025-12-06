from fastapi import FastAPI
from .database import Base, engine
from . import models
from .routers import users, patients, triages   # ← users aqui

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SGHSS - Backend")

app.include_router(users.router)      # ← rota de usuário
app.include_router(patients.router)
app.include_router(triages.router)

@app.get("/")
def root():
    return {"message": "API do SGHSS funcionando!"}






