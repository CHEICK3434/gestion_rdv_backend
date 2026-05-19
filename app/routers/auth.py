from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.deps import get_db
from app.schemas.user import UserCreate, UserOut
from app.schemas.token import Token
from app.services.auth_service import register_user, login_user
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["Authentification"])


class LoginPayload(BaseModel):
    email: str
    password: str


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, payload)


@router.post("/login", response_model=Token)
def login(payload: LoginPayload, db: Session = Depends(get_db)):
    return login_user(db, payload.email, payload.password)