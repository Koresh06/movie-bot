from typing import Protocol

from src.domain.entities.movie import Movie


class ExternalMovieProvider(Protocol):
    async def search(self, query: str) -> list[Movie]:
        ...
