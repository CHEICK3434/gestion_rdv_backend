from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.rendez_vous import StatutEnum
from app.schemas.user import UserOut


class RendezVousCreate(BaseModel):
    date_rdv: datetime
    message: Optional[str] = None


class RendezVousUpdate(BaseModel):
    statut: StatutEnum
    motif_refus: Optional[str] = None


class RendezVousOut(BaseModel):
    id: int
    client_id: int
    date_rdv: datetime
    message: Optional[str]
    statut: StatutEnum
    motif_refus: Optional[str]
    created_at: datetime
    client: UserOut

    