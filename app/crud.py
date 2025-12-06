from sqlalchemy.orm import Session
from . import models, schemas
import bcrypt
from datetime import datetime

# ============================================================
# USERS
# ============================================================

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_users(db: Session):
    return db.query(models.User).all()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    db_user = models.User(name=user.name, email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if user:
        db.delete(user)
        db.commit()
        return True
    return False


# ============================================================
# PATIENTS
# ============================================================

def get_patient(db: Session, patient_id: int):
    return db.query(models.Patient).filter(models.Patient.id == patient_id).first()

def get_patient_by_cpf(db: Session, cpf: str):
    return db.query(models.Patient).filter(models.Patient.cpf == cpf).first()

def get_patients(db: Session):
    return db.query(models.Patient).all()

def create_patient(db: Session, patient: schemas.PatientCreate):
    db_patient = models.Patient(nome=patient.nome, cpf=patient.cpf)
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

def update_patient(db: Session, patient_id: int, payload: schemas.PatientUpdate):
    patient = get_patient(db, patient_id)
    if not patient:
        return None
    if payload.nome is not None:
        patient.nome = payload.nome
    if payload.cpf is not None:
        patient.cpf = payload.cpf
    db.commit()
    db.refresh(patient)
    return patient

def delete_patient(db: Session, patient_id: int):
    patient = get_patient(db, patient_id)
    if patient:
        db.delete(patient)
        db.commit()
        return True
    return False


# ============================================================
# TRIAGES
# ============================================================

def get_triage(db: Session, triage_id: int):
    return db.query(models.Triage).filter(models.Triage.id == triage_id).first()


def get_triages(db: Session):
    return db.query(models.Triage).order_by(models.Triage.id.asc()).all()


def create_triage(db: Session, triage: schemas.TriageCreate):
    patient = get_patient(db, triage.patient_id)
    if not patient:
        raise ValueError("Paciente não encontrado")

    user = get_user(db, triage.user_id)
    if not user:
        raise ValueError("Usuário não encontrado")

    if triage.priority not in (1, 2, 3):
        raise ValueError("priority deve ser 1, 2 ou 3")

    db_triage = models.Triage(
        priority=triage.priority,
        description=triage.description,
        patient_id=triage.patient_id,
        user_id=triage.user_id,
        finished_at=None
    )
    db.add(db_triage)
    db.commit()
    db.refresh(db_triage)
    return db_triage


def update_triage(db: Session, triage_id: int, payload: schemas.TriageUpdate):
    triage = get_triage(db, triage_id)
    if not triage:
        return None

    if payload.priority is not None:
        if payload.priority not in (1, 2, 3):
            raise ValueError("priority deve ser 1, 2 ou 3")
        triage.priority = payload.priority

    if payload.description is not None:
        triage.description = payload.description

    db.commit()
    db.refresh(triage)
    return triage


def finish_triage(db: Session, triage_id: int):
    triage = get_triage(db, triage_id)
    if not triage:
        return None
    if triage.finished_at is not None:
        return triage

    triage.finished_at = datetime.utcnow()
    db.commit()
    db.refresh(triage)
    return triage


def delete_triage(db: Session, triage_id: int):
    triage = get_triage(db, triage_id)
    if not triage:
        return False
    db.delete(triage)
    db.commit()
    return True


# ============================================================
# QUEUE LOGIC
# ============================================================

def get_next_triage(db: Session):
    return db.query(models.Triage)\
        .filter(models.Triage.finished_at == None)\
        .order_by(models.Triage.priority.asc(), models.Triage.id.asc())\
        .first()

def get_triages_by_priority(db: Session):
    return db.query(models.Triage)\
        .filter(models.Triage.finished_at == None)\
        .order_by(models.Triage.priority.asc(), models.Triage.id.asc())\
        .all()


# ============================================================
# HISTÓRICO
# ============================================================

def get_triage_log(db: Session):
    return db.query(models.Triage)\
        .filter(models.Triage.finished_at != None)\
        .order_by(models.Triage.finished_at.desc())\
        .all()

def get_triage_log_by_patient(db: Session, patient_id: int):
    return db.query(models.Triage)\
        .filter(
            models.Triage.finished_at != None,
            models.Triage.patient_id == patient_id
        )\
        .order_by(models.Triage.finished_at.desc())\
        .all()

def get_last_finished_triage(db: Session):
    return db.query(models.Triage)\
        .filter(models.Triage.finished_at != None)\
        .order_by(models.Triage.finished_at.desc())\
        .first()
