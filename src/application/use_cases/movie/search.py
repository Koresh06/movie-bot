import logging
from dataclasses import dataclass

from src.application.dtos.movie import MovieDTO
from src.application.services.cache.base import BaseCacheService
from src.application.services.providers.base import ExternalMovieProvider
from src.application.use_cases.base import UseCaseRequest, UseCase
from src.infrastructure.database.transaction_manager.base import TransactionManager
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
    external_movie_provider: ExternalMovieProvider
    cache_service: BaseCacheService
    transaction_manager: TransactionManager

    async def __call__(
        self,
        command: SearchMoviesRequest,
    ) -> list[MovieDTO]:

        # 1️⃣ ВСЕГДА сначала ищем в БД
        movies = await self.movie_repository.search(
            command.query,
            limit=command.limit,
            offset=command.offset,
        )

        if movies:
            return [MovieDTO.from_entity(m) for m in movies]

        # 2️⃣ Если пусто — проверяем, был ли такой запрос
        if await self.cache_service.has_search(command.query):
            return []

        # 3️⃣ Идём во внешний API
        external_movies = await self.external_movie_provider.search(
            command.query
        )

        # 4️⃣ Сохраняем новые фильмы
        for movie in external_movies:
            exists = await self.movie_repository.get_by_external_id(
                movie.external_id
            )
            if not exists:
                await self.movie_repository.add(movie)
                await self.transaction_manager.commit()
                await self.cache_service.mark_movie(movie.external_id)

        # 5️⃣ Отмечаем запрос
        await self.cache_service.mark_search(command.query)

        # 6️⃣ Повторный поиск в БД
        movies = await self.movie_repository.search(
            command.query,
            limit=command.limit,
            offset=command.offset,
        )

        return [MovieDTO.from_entity(m) for m in movies]