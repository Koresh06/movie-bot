from dishka import Provider, provide, Scope

from src.core.mediator import Mediator


class MediatorProvider(Provider):
    scope = Scope.APP

    @provide
    def mediator(
        self,
    ) -> Mediator:
        mediator = Mediator()
        return mediator