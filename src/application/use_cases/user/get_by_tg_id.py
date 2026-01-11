import logging
from dataclasses import dataclass

from src.application.dtos.user import UserDTO
from src.application.use_cases.base import UseCaseRequest, UseCase

from src.infrastructure.repositories.user.base import BaseUserRepository


logger = logging.getLogger(__name__)


@dataclass(frozen=True, eq=False)
class GetUserByTgIdRequest(UseCaseRequest):
    tg_id: int
    # current_user_uuid: UUID 


@dataclass
class GetUserByTgIdUseCase(UseCase[GetUserByTgIdRequest, UserDTO | None]):
    user_repository: BaseUserRepository

    async def __call__(self, request: GetUserByTgIdRequest) -> UserDTO | None:
        user = await self.user_repository.get_by_tg_id(request.tg_id)

        if user is None:
            return None

        return UserDTO.from_entity(user)