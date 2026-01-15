from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.movie import Movie
from src.infrastructure.database.models.movie import MovieModel
from src.infrastructure.repositories.movie.base import BaseMovieRepository


class SQLAlchemyMovieRepository(BaseMovieRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_uuid(self, movie_uuid: UUID) -> Movie | None:
        query = select(MovieModel).where(MovieModel.uuid == movie_uuid)
        result = await self._session.execute(query)
        movie_model = result.scalar_one_or_none()
        return movie_model.to_entity() if movie_model else None
    
    async def get_by_external_id(self, external_id: str) -> Movie | None:
        query = select(MovieModel).where(MovieModel.external_id == external_id)
        result = await self._session.execute(query)
        movie_model = result.scalar_one_or_none()
        return movie_model.to_entity() if movie_model else None
    
    async def search(self, query: str, *, limit: int, offset: int) -> list[Movie]:
        stmt = (
            select(MovieModel)
            .where(MovieModel.title.ilike(f"%{query}%"))
            .order_by(MovieModel.release_date.desc())
            .limit(limit)
            .offset(offset)
        )

        result = await self._session.execute(stmt)
        return [movie.to_entity() for movie in result.scalars().all()]
    
    async def get_new(self, *, limit: int, offset: int) -> list[Movie]:
        stmt = (
            select(MovieModel)
            .where(MovieModel.is_new.is_(True))
            .order_by(MovieModel.release_date.desc())
            .limit(limit)
            .offset(offset)
        )

        result = await self._session.execute(stmt)
        return [movie.to_entity() for movie in result.scalars().all()]
    
    async def add(self, movies: Movie) -> None:
        movie_model = MovieModel.from_entity(movies)
        self._session.add(movie_model)

    async def save_many(self, movies: list[Movie]) -> None:
        models = [MovieModel.from_entity(movie) for movie in movies]
        self._session.add_all(models)