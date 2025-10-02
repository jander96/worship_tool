from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Body
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session

from app.core.security import SecurityService, get_security_service, oauth2_scheme
from app.data.db.session import get_session
from app.data.models import User, UserRole
from app.data.services.user_service import get_user_service, UserService
from app.presenter.schemes.auth import Token
from app.presenter.schemes.user import UserRead

auth_router = APIRouter(prefix="/auth", tags=["auth"])


@auth_router.post("/login", response_model=Token)
async def login(
        form_data: OAuth2PasswordRequestForm = Depends(),
        user_service: UserService = Depends(get_user_service),
        security_service: SecurityService = Depends(get_security_service),
):
    user = user_service.get_user_by_username(form_data.username)
    if not user or not security_service.verify_password(
            form_data.password, user.hashed_password
    ):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    access_token = security_service.create_access_token(
        {"sub": str(user.id), "role": user.role}
    )

    refresh = security_service.create_refresh_token(
        {"sub": str(user.id), "role": user.role}
    )
    return {
        "access_token": access_token,
        "refresh_token": refresh,
        "token_type": "bearer",
    }


@auth_router.post("/refresh", response_model=Token)
async def refresh_token(
        refresh_token: str = Body(..., embed=True),
        security_service: SecurityService = Depends(get_security_service),
        user_service: UserService = Depends(get_user_service),
):
    data = security_service.decode_refresh_token(refresh_token)
    if not data:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    user =  user_service.get_user(int(data["sub"]))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    access_token = security_service.create_access_token(
        {"sub": str(user.id), "role": user.role}
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,  # o uno nuevo si rotas
        "token_type": "bearer",
    }


async def get_current_user(
        token: str = Depends(oauth2_scheme),
        session: Session = Depends(get_session),
        security_service: SecurityService = Depends(get_security_service)
)-> UserRead:

    data = security_service.decode_access_token(token)
    if not data:
        raise HTTPException(status_code=401, detail="Invalid token")

    user =  session.get(User, int(data["sub"]))
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return UserRead.model_validate(user, from_attributes=True)

async  def get_current_active_user(
        user: Annotated[User,Depends(get_current_user)]
):
    if not user.is_active:
        raise HTTPException(status_code=400, detail="This user was disabled")
    return  user

async def required_leader(
        current_user: User = Depends(get_current_active_user)
):
    if current_user.role not in [UserRole.WORSHIP_LEADER]:
        raise HTTPException(status_code=403, detail="Operation not permitted")
    return current_user


@auth_router.get("/me", response_model=UserRead)
async def get_me(
        current_user: Annotated[User, Depends(get_current_active_user)]
):
    return current_user

