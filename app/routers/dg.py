from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db, require_role
from app.models.user import User, RoleEnum
from app.schemas.rendez_vous import RendezVousOut
from app.services.rdv_service import get_rdv_valides, get_stats

router = APIRouter(prefix="/dg", tags=["Directeur Général"])


@router.get("/rdv", response_model=List[RendezVousOut])
def voir_rdv_valides(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.dg))
):
    return get_rdv_valides(db)


@router.get("/stats")
def voir_statistiques(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.dg))
):
    return get_stats(db)