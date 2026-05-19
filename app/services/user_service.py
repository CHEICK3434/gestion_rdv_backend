from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User, RoleEnum
from app.schemas.user import UserUpdate
from app.utils.security import hash_password


def get_all_users(db: Session) -> list:
    return db.query(User).order_by(User.created_at.desc()).all()


def get_user_by_id(db: Session, user_id: int) -> User:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Utilisateur introuvable"
        )
    return user


def get_users_by_role(db: Session, role: RoleEnum) -> list:
    return db.query(User).filter(User.role == role).all()


def update_user(db: Session, user_id: int, payload: UserUpdate) -> User:
    user = get_user_by_id(db, user_id)
    if payload.nom:
        user.nom = payload.nom
    if payload.prenom:
        user.prenom = payload.prenom
    if payload.email:
        user.email = payload.email
    if payload.password:
        user.password = hash_password(payload.password)
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> dict:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Utilisateur introuvable"
        )
    db.delete(user)
    db.commit()
    return {"message": "Utilisateur supprimé avec succès"}