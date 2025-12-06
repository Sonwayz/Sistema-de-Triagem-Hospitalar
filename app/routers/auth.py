from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
import bcrypt
import jwt
from datetime import datetime, timedelta

from ..database import get_db
from .. import models

SECRET_KEY = "sua_chave_super_secreta"  # depois podemos trocar

router = APIRouter(prefix="/auth", tags=["Autenticação"])

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    # buscar usuário pelo email
    user = db.query(models.User).filter(models.User.email == form_data.username).first()

    if not user:
        raise HTTPException(status_code=400, detail="Email ou senha incorretos")

    # verificar senha
    if not bcrypt.checkpw(form_data.password.encode('utf-8'), user.password.encode('utf-8')):
        raise HTTPException(status_code=400, detail="Email ou senha incorretos")

    # gerar token JWT
    payload = {
        "sub": user.email,
        "exp": datetime.utcnow() + timedelta(hours=6)  # expira em 6h
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    return {"access_token": token, "token_type": "bearer"}
