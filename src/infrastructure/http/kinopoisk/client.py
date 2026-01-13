from typing import Any, Dict, Optional

import httpx


class KinopoiskApiError(Exception):
    pass


class KinopoiskClient:
    BASE_URL = "https://api.poiskkino.dev"

    def __init__(
        self,
        api_key: str,
        api_version: str = "v1.4",
        timeout: float = 10.0,
    ) -> None:
        self._api_key = api_key
        self._api_version = api_version
        self._client = httpx.AsyncClient(
            base_url=f"{self.BASE_URL}/{api_version}",
            headers={
                "X-API-KEY": api_key,
                "Accept": "application/json",
            },
            timeout=timeout,
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def _get(
        self,
        path: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        response: httpx.Response = await self._client.get(path, params=params)

        if response.status_code != 200:
            raise KinopoiskApiError(
                f"Kinopoisk API error {response.status_code}: {response.text}"
            )

        return response.json()

    # =========================
    # Public API methods
    # =========================

    async def get_movies(
        self,
        **filters: Any,
    ) -> Dict[str, Any]:
        """
        Пример:
        await client.get_movies(
            year=2023,
            **{"genres.name": "криминал"},
            **{"rating.imdb": "8-10"},
        )
        """
        return await self._get("/movie", params=filters)

    async def get_movie_by_id(self, movie_id: int) -> Dict[str, Any]:
        return await self._get(f"/movie/{movie_id}")

    async def search(
        self,
        query: str,
        **filters: Any,
    ) -> Dict[str, Any]:
        params = {"query": query, **filters}
        return await self._get("/movie/search", params=params)
    
    async def get_player_url(self, video_id: str) -> Dict[str, Any]:
        return await self._get(f"/video/{video_id}/getPlayerURL")


if __name__ == "__main__":
    import asyncio

    from src.core.config import settings

    async def main():
        client = KinopoiskClient(api_key=settings.movie_providers.kinopoisk.api_key)
        movie = await client.get_movie_by_id(9097909)
        print(movie)
        await client.close()

    asyncio.run(main())