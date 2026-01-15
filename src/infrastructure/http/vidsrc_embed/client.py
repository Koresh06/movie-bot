from typing import Any, Dict 
import httpx


class VidSrcEmbedClient:
    BASE_URL = "https://vidsrc-embed.ru"

    def __init__(self, timeout: float = 10.0) -> None:
        self._client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            timeout=timeout,
        )

    async def get_movie_embed(
        self,
        *,
        imdb_id: str | None = None,
        tmdb_id: int | None = None,
        ds_lang: str | None = None,
        sub_url: str | None = None,
        autoplay: bool | None = None,
    ) -> str:
        params = self._build_params(
            imdb=imdb_id,
            tmdb=tmdb_id,
            ds_lang=ds_lang,
            sub_url=sub_url,
            autoplay=autoplay,
        )

        response = await self._client.get("/embed/movie", params=params)
        response.raise_for_status()
        return str(response.url)

    async def get_tv_embed(
        self,
        *,
        imdb_id: str | None = None,
        tmdb_id: int | None = None,
        season: int | None = None,
        episode: int | None = None,
        ds_lang: str | None = None,
        sub_url: str | None = None,
        autoplay: bool | None = None,
        autonext: bool | None = None,
    ) -> str:
        params = self._build_params(
            imdb=imdb_id,
            tmdb=tmdb_id,
            season=season,
            episode=episode,
            ds_lang=ds_lang,
            sub_url=sub_url,
            autoplay=autoplay,
            autonext=autonext,
        )

        response = await self._client.get("/embed/tv", params=params)
        response.raise_for_status()
        return str(response.url)

    async def get_latest_movies(self, page: int) -> Dict[str, Any]:
        response = await self._client.get(f"/movies/latest/page-{page}.json")
        response.raise_for_status()
        return response.json()

    async def get_latest_tvshows(self, page: int) -> Dict[str, Any]:
        response = await self._client.get(f"/tvshows/latest/page-{page}.json")
        response.raise_for_status()
        return response.json()

    async def get_latest_episodes(self, page: int) -> Dict[str, Any]:
        response = await self._client.get(f"/episodes/latest/page-{page}.json")
        response.raise_for_status()
        return response.json()

    async def close(self) -> None:
        await self._client.aclose()

    @staticmethod
    def _build_params(**kwargs) -> Dict[str, str]:
        params: Dict[str, str] = {}

        for key, value in kwargs.items():
            if value is None:
                continue

            if isinstance(value, bool):
                params[key] = "1" if value else "0"
            else:
                params[key] = str(value)

        return params


# if __name__ == "__main__":
#     import asyncio

#     from src.core.config import settings

#     async def main():
#         client = VidSrcEmbedClient()
#         embed_url = await client.get_movie_embed(imdb_id="tt0111161")
#         print(embed_url)

#     asyncio.run(main())