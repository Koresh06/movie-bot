from dishka import Provider, Scope, provide

from src.application.factories.player_provider_factory import MoviePlayerProviderFactory
from src.infrastructure.http.vidsrc_embed.factory import VidSrcPlayerProviderFactory


class PlayerProviderProvider(Provider):
    scope = Scope.APP

    @provide
    def movie_player_provider_factory(
        self,
    ) -> MoviePlayerProviderFactory:
        return VidSrcPlayerProviderFactory()
