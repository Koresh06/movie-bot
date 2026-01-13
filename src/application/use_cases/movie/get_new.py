import logging
from dataclasses import dataclass

from src.application.dtos.movie import MovieDTO
from src.application.use_cases.base import UseCaseRequest, UseCase


from src.infrastructure.repositories.movie.base import BaseMovieRepository

logger = logging.getLogger(__name__)


@dataclass(frozen=True, eq=False)
class GetNewMoviesRequest(UseCaseRequest):
    limit: int = 10
    offset: int = 0


class GetNewMoviesUseCase(UseCase[GetNewMoviesRequest, list[MovieDTO]]):
    def __init__(self, movie_repository: BaseMovieRepository) -> None:
        self.movie_repository = movie_repository

    async def __call__(self, command: GetNewMoviesRequest) -> list[MovieDTO]:
        movies = await self.movie_repository.get_new(
            limit=command.limit,
            offset=command.offset,
        )

        return [MovieDTO.from_entity(movie) for movie in movies]