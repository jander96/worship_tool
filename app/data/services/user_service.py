from fastapi import HTTPException
from fastapi.params import Depends

from sqlmodel import Session, select, delete

from app.core.security import SecurityService, get_security_service
from app.data.db.session import get_session
from app.data.models import User
from app.presenter.schemes.user import UserCreate, UserRead, UserUpdate
from fastapi_pagination import Page, add_pagination, paginate




class UserService:
    def __init__(self, session: Session, security: SecurityService):
        self.session = session
        self.security = security

    def add_user(self, user: UserCreate):
        new_user = User.model_validate(user, update={'hashed_password': self.security.get_password_hash(user.password) })
        self.session.add(new_user)
        self.session.commit()
        return new_user

    def get_users(self)-> Page[UserRead]:
        query = select(User)
        result = self.session.exec(query).all()
        return paginate(result)

    def get_user(self, user_id: int) -> UserRead:
        query =  select(User).where(User.id == user_id)
        entity = self.session.exec(query).one_or_none()
        if entity is None:
            raise HTTPException(status_code=404, detail='User not found')
        return UserRead.model_validate(entity, from_attributes=True)

    def get_user_by_username(self, username: str) -> User:
        query =  select(User).where(User.username == username)
        entity = self.session.exec(query).one_or_none()
        if entity is None:
            raise HTTPException(status_code=404, detail='User not found')
        return entity

    def update_user(self, user_id: int, user: UserUpdate) -> UserRead:
        query =  select(User).where(User.id == user_id)
        entity = self.session.exec(query).one_or_none()
        if entity is None:
            raise HTTPException(status_code=404, detail='User not found')
        updated_user = entity.sqlmodel_update(user.model_dump(exclude_unset=True))
        self.session.add(updated_user)
        self.session.commit()
        self.session.refresh(updated_user)
        return UserRead.model_validate(updated_user, from_attributes=True)

    def delete_user(self, user_id: int):
        query = select(User).where(User.id == user_id)
        user = self.session.exec(query).one_or_none()
        if user is None:
            raise HTTPException(status_code=404, detail='User not found')
        self.session.delete(user)
        self.session.commit()


def get_user_service(
        session :Session = Depends(get_session),
security_service: SecurityService = Depends(get_security_service)
) -> UserService:
    return UserService(session, security_service)
