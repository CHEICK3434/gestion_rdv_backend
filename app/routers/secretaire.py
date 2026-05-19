from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db, require_role
from app.models.user import User, RoleEnum
from app.schemas.rendez_vous import RendezVousUpdate, RendezVousOut
from app.services.rdv_service import get_tous_rdv, update_rdv

router = APIRouter(prefix="/secretaire", tags=["Secrétaire"])


@router.get("/rdv", response_model=List[RendezVousOut])
def voir_toutes_demandes(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.secretaire))
):
    return get_tous_rdv(db)


@router.patch("/rdv/{rdv_id}", response_model=RendezVousOut)
def traiter_demande(
    rdv_id: int,
    payload: RendezVousUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.secretaire))
):
    return update_rdv(db, rdv_id, payload)