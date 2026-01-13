from uuid import UUID
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy import Integer, String

from src.domain.entities.user import User
from src.infrastructure.database.models.base import (
    BaseModel,
    CreatedAtMixin,
    UpdatedAtMixin,
)


class UserModel(BaseModel, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "users"

    uuid: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        unique=True,
    )
    tg_id: Mapped[int] = mapped_column(Integer, unique=True)
    first_name: Mapped[str] = mapped_column(String)
    username: Mapped[str] = mapped_column(String, nullable=True)
    last_name: Mapped[str] = mapped_column(String, nullable=True)

    movies_rel = relationship(
        "MovieModel",
        back_populates="user_rel",
        cascade="all, delete-orphan",
    )


    @classmethod
    def from_entity(cls, user: "User") -> "UserModel":
        return cls(
            uuid=user.uuid,
            tg_id=user.tg_id,
            first_name=user.first_name,
            username=user.username,
            last_name=user.last_name,
        )

    def to_entity(self) -> "User":
        return User(
            uuid=self.uuid,
            tg_id=self.tg_id,
            first_name=self.first_name,
            username=self.username,
            last_name=self.last_name,
        )