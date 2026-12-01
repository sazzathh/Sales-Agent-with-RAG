from typing import Annotated, TypeAlias

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from app.db.session import SessionDep

from app.modules.users.models import User
from app.modules.users.repositories import UserRepository
from app.modules.users.services import UserService

from app.modules.users.schemas import Role
from app.core.exceptions.errors import ForbiddenError


def get_user_service(session: SessionDep) -> UserService:
    return UserService(UserRepository(session))



UserServiceDep:TypeAlias = Annotated[UserService, Depends(dependency=get_user_service)]

oauth2_scheme: OAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], 
                           service: UserServiceDep) -> User:
    return await service.get_user_by_token(token)


CurrentUserDep: TypeAlias = Annotated[User, Depends(dependency=get_current_user)]

async def require_admin(user: CurrentUserDep) -> User:
    if user.role != Role.ADMIN:
        raise ForbiddenError("Admins only")
    return user

AdminDep: TypeAlias = Annotated[User, Depends(dependency=require_admin)]