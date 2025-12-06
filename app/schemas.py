from pydantic import BaseModel
from datetime import datetime

# ========================
# USERS
# ========================

class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        from_attributes = True


# ========================
# PATIENTS
# ========================

class PatientBase(BaseModel):
    nome: str
    cpf: str | None = None

class PatientCreate(PatientBase):
    pass

class PatientUpdate(BaseModel):
    nome: str | None = None
    cpf: str | None = None

class Patient(PatientBase):
    id: int

    class Config:
        from_attributes = True


# ========================
# TRIAGE (IN-FILA)
# ========================

class TriageBase(BaseModel):
    priority: int
    description: str | None = None
    patient_id: int
    user_id: int

class TriageCreate(TriageBase):
    pass

class TriageUpdate(BaseModel):
    priority: int | None = None
    description: str | None = None


class TriageOut(TriageBase):
    id: int

    class Config:
        from_attributes = True


# ========================
# TRIAGE LOG (HISTÓRICO)
# ========================

class TriageLogBase(BaseModel):
    id: int
    priority: int
    description: str | None = None
    finished_at: datetime
    patient_id: int
    user_id: int

class TriageLogOut(TriageLogBase):
    class Config:
        from_attributes = True
