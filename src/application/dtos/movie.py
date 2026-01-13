from dataclasses import dataclass
from datetime import date
from uuid import UUID

from src.domain.entities.movie import Movie


@dataclass(frozen=True, eq=False, kw_only=True)
class MovieDTO:
    uuid: UUID
    external_id: str
    title: str
    description: str | None
    year: int
    genres: list[str]
    poster_url: str | None
    release_date: date

    @classmethod
    def from_entity(cls, movie: Movie):
        return cls(
            uuid=movie.uuid,
            external_id=movie.external_id,
            title=movie.title,
            description=movie.description,
            year=movie.year,
            genres=movie.genres,
            poster_url=movie.poster_url,
            release_date=movie.release_date,
        )