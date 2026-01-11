from dishka import Provider, provide, Scope


class ServicesProvider(Provider):
    scope = Scope.REQUEST