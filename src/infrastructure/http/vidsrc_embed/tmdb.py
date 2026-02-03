from src.application.services.player_provider import BaseMovieEmbedProvider
from src.infrastructure.http.vidsrc_embed.base import BaseVidSrcClient


class VidSrcTmdbMovieProvider(
    BaseVidSrcClient,
    BaseMovieEmbedProvider,
):
    def __init__(
        self,
        *,
        tmdb_id: int,
        timeout: float = 10.0,
    ) -> None:
        super().__init__(timeout=timeout)
        self.tmdb_id = tmdb_id

    async def get_movie_embed(self) -> str:
        params = self._build_params(tmdb=self.tmdb_id)
        return await self._get("/embed/movie", params=params)

    async def get_tv_embed(
        self,
        *,
        season: int,
        episode: int,
    ) -> str:
        params = self._build_params(
            tmdb=self.tmdb_id,
            season=season,
            episode=episode,
        )
        return await self._get("/embed/tv", params=params)
