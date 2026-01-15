import logging
from dataclasses import dataclass

from src.application.exceptions.movie import MovieNotFoundError
from src.application.use_cases.base import UseCaseRequest, UseCase


from src.infrastructure.http.vidsrc_embed.client import VidSrcEmbedClient
from src.infrastructure.repositories.movie.base import BaseMovieRepository

logger = logging.getLogger(__name__)


@dataclass(frozen=True, eq=False)
class GetMoviePlayerRequest(UseCaseRequest):
    external_id: str


@dataclass
class GetMoviePlayerUrlUseCase(UseCase[GetMoviePlayerRequest, str]):
    movie_repository: BaseMovieRepository
    vidsrc_client: VidSrcEmbedClient

    async def __call__(self, command: GetMoviePlayerRequest) -> str:
        movie = await self.movie_repository.get_by_external_id(command.external_id)

        if not movie:
            raise MovieNotFoundError()

        return await self.vidsrc_client.get_movie_embed(
            imdb_id=movie.external_id
        )
