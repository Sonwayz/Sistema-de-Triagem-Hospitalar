from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas, crud

router = APIRouter(prefix="/triages", tags=["Triages"])

# -----------------------
# CREATE
# -----------------------
@router.post("/", response_model=schemas.TriageOut)
def create_triage(payload: schemas.TriageCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_triage(db, payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# -----------------------
# LIST ALL TRIAGES (ATIVAS E FINALIZADAS)
# -----------------------
@router.get("/", response_model=list[schemas.TriageOut])
def list_triages(db: Session = Depends(get_db)):
    return crud.get_triages(db)


# ==================================================
#  ROTAS FIXAS — vêm ANTES da rota dinâmica {id}
# ==================================================

# -----------------------
# GET NEXT IN QUEUE
# -----------------------
@router.get("/next", response_model=schemas.TriageOut)
def get_next_triage(db: Session = Depends(get_db)):
    next_triage = crud.get_next_triage(db)
    if not next_triage:
        raise HTTPException(status_code=404, detail="Nenhum paciente na fila")
    return next_triage


# -----------------------
# LIST BY PRIORITY
# -----------------------
@router.get("/by_priority", response_model=list[schemas.TriageOut])
def triages_by_priority(db: Session = Depends(get_db)):
    return crud.get_triages_by_priority(db)


# -----------------------
# FINISH TRIAGE
# -----------------------
@router.post("/{triage_id}/finish", response_model=schemas.TriageLogOut)
def finish_triage(triage_id: int, db: Session = Depends(get_db)):
    result = crud.finish_triage(db, triage_id)
    if not result:
        raise HTTPException(status_code=404, detail="Triagem não encontrada")
    return result


# -----------------------
# LOG: LIST ALL FINISHED
# -----------------------
@router.get("/log", response_model=list[schemas.TriageLogOut])
def list_log(db: Session = Depends(get_db)):
    return crud.get_triage_log(db)


# -----------------------
# LOG: LIST BY PATIENT
# -----------------------
@router.get("/log/patient/{patient_id}", response_model=list[schemas.TriageLogOut])
def list_log_by_patient(patient_id: int, db: Session = Depends(get_db)):
    return crud.get_triage_log_by_patient(db, patient_id)


# -----------------------
# LOG: MOST RECENT
# -----------------------
@router.get("/log/last", response_model=schemas.TriageLogOut)
def last_log(db: Session = Depends(get_db)):
    last = crud.get_last_finished_triage(db)  # <-- AGORA ESTÁ 100% CORRETO
    if not last:
        raise HTTPException(status_code=404, detail="Nenhum atendimento finalizado ainda")
    return last


# ==================================================
#  ROTA DINÂMICA POR ÚLTIMO
# ==================================================

# -----------------------
# GET BY ID
# -----------------------
@router.get("/{triage_id}", response_model=schemas.TriageOut)
def get_triage(triage_id: int, db: Session = Depends(get_db)):
    triage = crud.get_triage(db, triage_id)
    if not triage:
        raise HTTPException(status_code=404, detail="Triagem não encontrada")
    return triage
