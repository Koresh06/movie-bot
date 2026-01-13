import logging
from dataclasses import dataclass

from src.application.dtos.movie import MovieDTO
from src.application.use_cases.base import UseCaseRequest, UseCase


from src.infrastructure.repositories.movie.base import BaseMovieRepository

logger = logging.getLogger(__name__)


@dataclass(frozen=True, eq=False)
class SearchMoviesRequest(UseCaseRequest):
    query: str
    limit: int = 10
    offset: int = 0

@dataclass
class SearchMoviesUseCase(UseCase[SearchMoviesRequest, list[MovieDTO]]):
    movie_repository: BaseMovieRepository

    async def __call__(self, command: SearchMoviesRequest) -> list[MovieDTO]:
        movies = await self.movie_repository.searsh(
            query=command.query,
            limit=command.limit,
            offset=command.offset,
        )

        return [MovieDTO.from_entity(movie) for movie in movies]