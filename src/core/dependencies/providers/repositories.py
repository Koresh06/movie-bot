from dishka import Provider, provide, Scope
from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.repositories.movie.base import BaseMovieRepository
from src.infrastructure.repositories.movie.sqlalchemy_repository import SQLAlchemyMovieRepository
from src.infrastructure.repositories.user.base import BaseUserRepository
from src.infrastructure.repositories.user.sqlalchemy_repository import SQLAlchemyUserRepository


class RepositoriesProvider(Provider):
    scope = Scope.REQUEST

    @provide
    def user_repository(self, session: AsyncSession) -> BaseUserRepository:
        return SQLAlchemyUserRepository(session=session)
    
    @provide
    def movie_repository(self, session: AsyncSession) -> BaseMovieRepository:
        return SQLAlchemyMovieRepository(session=session)