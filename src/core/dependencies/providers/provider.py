from dishka import Provider, provide, Scope

from src.application.services.providers.omdb import OmdbMovieProvider
from src.application.services.providers.tmdb import TmdbMovieProvider
from src.infrastructure.http.omdb.client import OmdbClient
from src.infrastructure.http.tmdb.client import TmdbClient
from src.application.services.providers.base import ExternalMovieProvider


class ExternalMovieProvidersProvider(Provider):
    scope = Scope.APP

    # @provide
    # def omdb_movie_provider(
    #     self,
    #     client: OmdbClient,
    # ) -> ExternalMovieProvider:
    #     return OmdbMovieProvider(client)
    
    @provide
    def tmdb_movie_provider(
        self,
        client: TmdbClient,
    ) -> ExternalMovieProvider:
        return TmdbMovieProvider(client)

