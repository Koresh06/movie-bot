from dataclasses import dataclass
from datetime import date, timedelta
from uuid import UUID

from .base import Entity


@dataclass(kw_only=True)
class Movie(Entity):
    user_uuid: UUID
    external_id: str
    title: str
    description: str | None
    year: int
    genres: list[str]
    poster_url: str | None
    release_date: date

    def __hash__(self):
        return hash(self.external_id)
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Movie):
            return NotImplemented
        return self.external_id == other.external_id
    
    def __str__(self) -> str:
        return f"{self.title} ({self.year})"
    
    def __repr__(self) -> str:
        return f"Movie(external_id={self.external_id}, title={self.title}, year={self.year})"
    
    def is_new(self, now: date) -> bool:
        return self.release_date >= now - timedelta(days=365)
