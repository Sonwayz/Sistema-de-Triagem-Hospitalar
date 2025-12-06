from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models, schemas

router = APIRouter(prefix="/patients", tags=["Patients"])

# CREATE
@router.post("/", response_model=schemas.Patient)
def create_patient_endpoint(patient: schemas.PatientCreate, db: Session = Depends(get_db)):
    db_patient = models.Patient(
        nome=patient.nome,
        cpf=patient.cpf
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


# LIST ALL
@router.get("/", response_model=list[schemas.Patient])
def list_patients_endpoint(db: Session = Depends(get_db)):
    return db.query(models.Patient).all()


# GET BY ID
@router.get("/{patient_id}", response_model=schemas.Patient)
def get_patient_endpoint(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(models.Patient).filter(models.Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Paciente não encontrado!")
    return patient


# DELETE
@router.delete("/{patient_id}")
def delete_patient_endpoint(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(models.Patient).filter(models.Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Paciente não encontrado!")
    db.delete(patient)
    db.commit()
    return {"message": "Paciente deletado com sucesso!"}
