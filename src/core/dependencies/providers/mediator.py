from dishka import Provider, provide, Scope

from src.application.mediator import Mediator
from src.application.use_cases.user.create import CreateUserRequest, CreateUserUseCase
from src.application.use_cases.user.get_by_tg_id import GetUserByTgIdRequest, GetUserByTgIdUseCase


class MediatorProvider(Provider):
    scope = Scope.REQUEST

    @provide
    def mediator(
        self,
        create_user_uc: CreateUserUseCase,
        get_user_by_tg_id_uc: GetUserByTgIdUseCase,
    ) -> Mediator:
        mediator = Mediator()

        # users
        mediator.register(CreateUserRequest, create_user_uc)
        mediator.register(GetUserByTgIdRequest, get_user_by_tg_id_uc)


        return mediator