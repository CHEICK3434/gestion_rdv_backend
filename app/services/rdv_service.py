from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.rendez_vous import RendezVous, StatutEnum
from app.models.user import User
from app.schemas.rendez_vous import RendezVousCreate, RendezVousUpdate


def creer_rdv(db: Session, payload: RendezVousCreate, client_id: int) -> RendezVous:
    rdv = RendezVous(
        client_id=client_id,
        date_rdv=payload.date_rdv,
        message=payload.message,
        statut=StatutEnum.en_attente
    )
    db.add(rdv)
    db.commit()
    db.refresh(rdv)
    return rdv


def get_mes_rdv(db: Session, client_id: int) -> list:
    return db.query(RendezVous).filter(
        RendezVous.client_id == client_id
    ).order_by(RendezVous.created_at.desc()).all()


def get_tous_rdv(db: Session) -> list:
    return db.query(RendezVous).order_by(
        RendezVous.created_at.desc()
    ).all()


def get_rdv_valides(db: Session) -> list:
    return db.query(RendezVous).filter(
        RendezVous.statut == StatutEnum.valide
    ).order_by(RendezVous.date_rdv).all()


def update_rdv(db: Session, rdv_id: int, payload: RendezVousUpdate) -> RendezVous:
    rdv = db.query(RendezVous).filter(RendezVous.id == rdv_id).first()
    if not rdv:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rendez-vous introuvable"
        )
    rdv.statut = payload.statut
    if payload.motif_refus:
        rdv.motif_refus = payload.motif_refus
    db.commit()
    db.refresh(rdv)
    return rdv


def get_stats(db: Session) -> dict:
    total = db.query(RendezVous).count()
    en_attente = db.query(RendezVous).filter(RendezVous.statut == StatutEnum.en_attente).count()
    valides = db.query(RendezVous).filter(RendezVous.statut == StatutEnum.valide).count()
    refuses = db.query(RendezVous).filter(RendezVous.statut == StatutEnum.refuse).count()
    return {
        "total": total,
        "en_attente": en_attente,
        "valides": valides,
        "refuses": refuses
    }