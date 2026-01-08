from dishka import Provider, provide, Scope
from sqlalchemy.ext.asyncio import AsyncSession


class RepositoriesProvider(Provider):
    scope = Scope.REQUEST

    # @provide
    # def user_repository(self, session: AsyncSession) -> BaseUserRepository:
    #     return SQLAlchemyUserRepository(session=session)