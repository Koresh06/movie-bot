from dishka import Provider, provide, Scope

from src.application.use_cases.user.create import CreateUserUseCase
from src.application.use_cases.user.get_by_tg_id import GetUserByTgIdUseCase
from src.infrastructure.database.transaction_manager.base import TransactionManager
from src.infrastructure.repositories.user.base import BaseUserRepository


class UseCasesProvider(Provider):
    scope = Scope.REQUEST

    @provide
    def register_user_use_case(
        self,
        user_repository: BaseUserRepository,
        transaction_manager: TransactionManager,
    ) -> CreateUserUseCase:
        return CreateUserUseCase(
            user_repository=user_repository,
            transaction_manager=transaction_manager,
        )
    
    @provide
    def get_user_by_tg_id_use_case(
        self,
        user_repository: BaseUserRepository,
    ) -> GetUserByTgIdUseCase:
        return GetUserByTgIdUseCase(user_repository=user_repository)
