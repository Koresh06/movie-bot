from src.application.services.player_provider import BaseMovieEmbedProvider
from src.infrastructure.http.vidsrc_embed.base import BaseVidSrcClient


class VidSrcImdbMovieProvider(
    BaseVidSrcClient,
    BaseMovieEmbedProvider,
):
    def __init__(
        self,
        *,
        imdb_id: str,
        timeout: float = 10.0,
    ) -> None:
        super().__init__(timeout=timeout)
        self.imdb_id = imdb_id

    async def get_movie_embed(self) -> str:
        params = self._build_params(imdb=self.imdb_id)
        return await self._get("/embed/movie", params=params)

    async def get_tv_embed(
        self,
        *,
        season: int,
        episode: int,
    ) -> str:
        params = self._build_params(
            imdb=self.imdb_id,
            season=season,
            episode=episode,
        )
        return await self._get("/embed/tv", params=params)
