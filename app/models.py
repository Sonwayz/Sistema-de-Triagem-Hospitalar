from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

# ============================
# USERS
# ============================
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(80), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password = Column(String(200), nullable=False)

    # Relacionamento com triagens
    triages = relationship("Triage", back_populates="user")


# ============================
# PATIENTS
# ============================
class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    cpf = Column(String(14), unique=True, nullable=True)

    # Relacionamento com triagens
    triages = relationship("Triage", back_populates="patient")


# ============================
# TRIAGE
# ============================
class Triage(Base):
    __tablename__ = "triages"

    id = Column(Integer, primary_key=True, index=True)
    priority = Column(Integer, nullable=False)  # 1=vermelho, 2=amarelo, 3=verde
    description = Column(String(255), nullable=True)

    # status: waiting / finished
    status = Column(String(20), nullable=False, default="waiting")

    # hora de finalização (somente quando finaliza)
    finished_at = Column(DateTime, nullable=True)

    # relações
    patient_id = Column(Integer, ForeignKey("patients.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    patient = relationship("Patient", back_populates="triages")
    user = relationship("User", back_populates="triages")
