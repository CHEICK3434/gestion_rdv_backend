from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.deps import get_db, get_current_user, require_role
from app.models.user import User, RoleEnum
from app.schemas.user import UserOut, UserUpdate
from app.services.user_service import get_all_users, get_user_by_id, get_users_by_role, update_user, delete_user

router = APIRouter(prefix="/users", tags=["Utilisateurs"])


# Voir son propre profil
@router.get("/me", response_model=UserOut)
def mon_profil(
    current_user: User = Depends(get_current_user)
):
    return current_user


# Mettre à jour son propre profil
@router.patch("/me", response_model=UserOut)
def modifier_mon_profil(
    payload: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return update_user(db, current_user.id, payload)


# Liste tous les utilisateurs (secrétaire et DG)
@router.get("/", response_model=List[UserOut])
def liste_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.secretaire, RoleEnum.dg))
):
    return get_all_users(db)


# Liste par rôle (secrétaire et DG)
@router.get("/role/{role}", response_model=List[UserOut])
def users_par_role(
    role: RoleEnum,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.secretaire, RoleEnum.dg))
):
    return get_users_by_role(db, role)


# Voir un utilisateur par ID (secrétaire et DG)
@router.get("/{user_id}", response_model=UserOut)
def voir_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.secretaire, RoleEnum.dg))
):
    return get_user_by_id(db, user_id)


# Supprimer un utilisateur (DG seulement)
@router.delete("/{user_id}")
def supprimer_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(RoleEnum.dg))
):
    return delete_user(db, user_id)