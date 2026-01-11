import logging
from dataclasses import dataclass

from src.domain.entities.user import User

from src.application.dtos.user import UserDTO
from src.application.use_cases.base import UseCaseRequest, UseCase

from src.infrastructure.database.transaction_manager.base import TransactionManager
from src.infrastructure.repositories.user.base import BaseUserRepository


logger = logging.getLogger(__name__)


@dataclass(frozen=True, eq=False)
class CreateUserRequest(UseCaseRequest):
    tg_id: int
    first_name: str
    username: str | None = None
    last_name: str | None = None


@dataclass(frozen=True, eq=False)
class CreateUserUseCase(UseCase[CreateUserRequest, UserDTO]):
    user_repository: BaseUserRepository
    transaction_manager: TransactionManager

    async def __call__(self, request: CreateUserRequest) -> UserDTO:
        user = User(
            tg_id=request.tg_id,
            first_name=request.first_name,
            username=request.username,
            last_name=request.last_name,

        )

        try:
            await self.user_repository.create(user)
            await self.transaction_manager.commit()
        except Exception as e:
            raise

        return UserDTO.from_entity(user)