from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.domain.entities.user import User


@dataclass(frozen=True, eq=False, kw_only=True)
class UserDTO:
    uuid: UUID
    tg_id: int
    first_name: str
    username: str | None
    last_name: str | None
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_entity(cls, user: User) -> "UserDTO":
        return UserDTO(
            uuid=user.uuid,
            tg_id=user.tg_id,
            first_name=user.first_name,
            username=user.username,
            last_name=user.last_name, 
            created_at=user.created_at,
            updated_at=user.updated_at,
        )