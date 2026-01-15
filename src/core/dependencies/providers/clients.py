from dishka import Provider, provide, Scope

from src.core.config import settings
from src.infrastructure.http.omdb.client import OmdbClient
from src.infrastructure.http.vidsrc_embed.client import VidSrcEmbedClient


class ExternalClientsProvider(Provider):
    scope = Scope.APP

    @provide
    def omdb_client(self) -> OmdbClient:
        return OmdbClient(
            api_key=settings.movie_providers.omdb.api_key,
        )

    @provide
    def vidsrc_client(self) -> VidSrcEmbedClient:
        return VidSrcEmbedClient()

