from dishka import Provider, provide, Scope

from src.application.services.providers.omdb import OmdbMovieProvider
from src.infrastructure.http.omdb.client import OmdbClient
from src.application.services.providers.base import ExternalMovieProvider


class ExternalMovieProvidersProvider(Provider):
    scope = Scope.APP

    @provide
    def omdb_movie_provider(
        self,
        client: OmdbClient,
    ) -> ExternalMovieProvider:
        return OmdbMovieProvider(client)
