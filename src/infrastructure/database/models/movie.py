from datetime import date
from uuid import UUID
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy import ARRAY, Boolean, ForeignKey, Integer, String, Date

from src.domain.entities.movie import Movie
from src.infrastructure.database.models.base import (
    BaseModel,
    CreatedAtMixin,
    UpdatedAtMixin,
)

if TYPE_CHECKING:
    from src.infrastructure.database.models import UserModel


class MovieModel(BaseModel, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "movies"

    uuid: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        unique=True,
    )
    user_uuid: Mapped[UUID] = mapped_column(ForeignKey("users.uuid"))
    external_id: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(255), index=True)
    description: Mapped[str | None] = mapped_column(String, nullable=True)
    year: Mapped[int] = mapped_column(Integer)
    genres: Mapped[list[str]] = mapped_column(
        ARRAY(String),
        nullable=False,
        default=list,
    )
    poster_url: Mapped[str | None] = mapped_column(String, nullable=True)
    release_date: Mapped[date] = mapped_column(Date)
    is_new: Mapped[bool] = mapped_column(Boolean, default=False)

    user_rel: Mapped["UserModel"] = relationship(
        "UserModel",
        back_populates="movies_rel",
    )

    @classmethod
    def from_entity(cls, movie: "Movie"):
        return cls(
            uuid=movie.uuid,
            user_uuid=movie.user_uuid,
            external_id=movie.external_id,
            title=movie.title,
            description=movie.description,
            year=movie.year,
            genres=movie.genres,
            poster_url=movie.poster_url,
            release_date=movie.release_date,
        )
    
    def to_entity(self) -> "Movie":
        return Movie(
            uuid=self.uuid,
            user_uuid=self.user_uuid,
            external_id=self.external_id,
            title=self.title,
            description=self.description,
            year=self.year,
            genres=self.genres,
            poster_url=self.poster_url,
            release_date=self.release_date,
        )
