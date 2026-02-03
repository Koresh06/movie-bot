from typing import Any, Dict

from src.infrastructure.http.client_factory import create_async_http_client


class TmdbApiError(Exception):
    pass


class TmdbClient:
    def __init__(self, api_key: str) -> None:
        self._api_key = api_key
        self._client = create_async_http_client(
            base_url="https://api.themoviedb.org/3"
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def _get(
        self,
        path: str,
        *,
        params: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        params = params or {}
        params["api_key"] = self._api_key

        response = await self._client.get(path, params=params)

        if not response.is_success:
            raise TmdbApiError(
                f"TMDB error {response.status_code}: {response.text}"
            )

        return response.json()

    # =========================
    # PUBLIC API
    # =========================

    async def search(
        self,
        query: str,
        *,
        language: str = "ru-RU",
        page: int = 1,
    ) -> Dict[str, Any]:
        return await self._get(
            "/search/movie",
            params={
                "query": query,
                "language": language,
                "page": page,
            },
        )

    async def movie_details(
        self,
        movie_id: int,
        *,
        language: str = "ru-RU",
    ) -> Dict[str, Any]:
        return await self._get(
            f"/movie/{movie_id}",
            params={"language": language},
        )

    async def recommendations(
        self,
        movie_id: int,
        *,
        language: str = "ru-RU",
        page: int = 1,
    ) -> Dict[str, Any]:
        return await self._get(
            f"/movie/{movie_id}/recommendations",
            params={
                "language": language,
                "page": page,
            },
        )
    
    async def get_by_id(
        self,
        imdb_id: str,
        *,
        language: str = "ru-RU",
    ) -> Dict[str, Any]:
        return await self._get(
            f"/movie/{imdb_id}",
            params={"language": language},
        )


if __name__ == "__main__":
    import asyncio

    async def main():
        client = TmdbClient("adbceb9d93edb005d2adb5089f16f596")
        result = await client.search("Халк")
        print(result)
        await client.close()

    asyncio.run(main())