from sqlalchemy import Column, Integer, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum


class StatutEnum(str, enum.Enum):
    en_attente = "en_attente"
    valide = "valide"
    refuse = "refuse"


class RendezVous(Base):
    __tablename__ = "rendez_vous"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    date_rdv = Column(DateTime(timezone=True), nullable=False)
    message = Column(Text, nullable=True)
    statut = Column(Enum(StatutEnum), default=StatutEnum.en_attente, nullable=False)
    motif_refus = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    client = relationship("User", back_populates="rendez_vous")