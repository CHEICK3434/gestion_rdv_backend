from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db, require_role
from app.models.user import User, RoleEnum
from app.schemas.rendez_vous import RendezVousCreate, RendezVousOut
from app.services.rdv_service import creer_rdv, get_mes_rdv

router = APIRouter(prefix="/client", tags=["Client"])


@router.post("/rdv", response_model=RendezVousOut, status_code=status.HTTP_201_CREATED)
def creer_demande(
    payload: RendezVousCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.client))
):
    return creer_rdv(db, payload, current_user.id)


@router.get("/rdv", response_model=List[RendezVousOut])
def mes_demandes(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.client))
):
    return get_mes_rdv(db, current_user.id)