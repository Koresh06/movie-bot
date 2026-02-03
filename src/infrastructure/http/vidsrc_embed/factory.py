from src.application.factories.player_provider_factory import MoviePlayerProviderFactory
from src.application.services.player_provider import BaseMovieEmbedProvider
from src.infrastructure.http.vidsrc_embed.imdb import VidSrcImdbMovieProvider
from src.infrastructure.http.vidsrc_embed.tmdb import VidSrcTmdbMovieProvider


class VidSrcPlayerProviderFactory(MoviePlayerProviderFactory):
    def __call__(
        self,
        *,
        external_id: str,
    ) -> BaseMovieEmbedProvider:
        provider, value = external_id.split(":", 1)

        if provider == "imdb":
            return VidSrcImdbMovieProvider(imdb_id=value)

        if provider == "tmdb":
            return VidSrcTmdbMovieProvider(tmdb_id=int(value))

        raise ValueError(f"Unsupported external id: {external_id}")
