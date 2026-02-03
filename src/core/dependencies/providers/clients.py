from dishka import Provider, provide, Scope

from src.core.config import settings
from src.infrastructure.http.omdb.client import OmdbClient
from src.infrastructure.http.tmdb.client import TmdbClient


class ExternalClientsProvider(Provider):
    scope = Scope.APP

    @provide
    def omdb_client(self) -> OmdbClient:
        return OmdbClient(
            api_key=settings.movie_providers.omdb.api_key,
        )
    
    @provide
    def tmdb_client(self) -> TmdbClient:
        return TmdbClient(
            api_key=settings.movie_providers.tmdb.api_key,
        )