from typing import Any, Dict, Optional

import httpx


class OmdbApiError(Exception):
    pass


class OmdbClient:
    BASE_URL = "http://www.omdbapi.com/"
    POSTER_URL = "http://img.omdbapi.com/"

    def __init__(
        self,
        api_key: str,
        timeout: float = 10.0,
    ) -> None:
        self._api_key = api_key
        self._client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            timeout=timeout,
        )

    async def close(self) -> None:
        await self._client.aclose()

    async def _request(self, params: Dict[str, Any]) -> Dict[str, Any]:
        params["apikey"] = self._api_key

        response = await self._client.get("", params=params)
        data = response.json()

        if not response.is_success:
            raise OmdbApiError(f"HTTP {response.status_code}: {response.text}")

        if data.get("Response") == "False":
            raise OmdbApiError(data.get("Error", "Unknown OMDb error"))

        return data

    # =========================
    # Public API
    # =========================

    async def get_by_id(
        self,
        imdb_id: str,
        *,
        plot: str = "short",
    ) -> Dict[str, Any]:
        """
        imdb_id: tt1285016
        plot: short | full
        """
        return await self._request(
            {
                "i": imdb_id,
                "plot": plot,
            }
        )

    async def get_by_title(
        self,
        title: str,
        *,
        year: Optional[int] = None,
        type_: Optional[str] = None,
        plot: str = "short",
    ) -> Dict[str, Any]:
        params: Dict[str, Any] = {
            "t": title,
            "plot": plot,
        }

        if year:
            params["y"] = year
        if type_:
            params["type"] = type_

        return await self._request(params)

    async def search(
        self,
        query: str,
        *,
        page: int = 1,
        year: Optional[int] = None,
        type_: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        query: search string
        page: 1–100
        """
        params: Dict[str, Any] = {
            "s": query,
            "page": page,
        }

        if year:
            params["y"] = year
        if type_:
            params["type"] = type_

        return await self._request(params)

    def poster_url(
        self,
        imdb_id: str,
        *,
        size: Optional[int] = None,
    ) -> str:
        """
        size: optional poster width
        """
        params = {
            "apikey": self._api_key,
            "i": imdb_id,
        }

        if size:
            params["h"] = size

        query = "&".join(f"{k}={v}" for k, v in params.items())
        return f"{self.POSTER_URL}?{query}"



# if __name__ == "__main__":
#     import asyncio

#     from src.core.config import settings

#     async def main():
#         client = OmdbClient(api_key=settings.movie_providers.omdb.api_key)
#         movie = await client.get_by_title("Spiderman")
#         print(movie)
#         print(f"https://www.imdb.com/title/{movie['imdbID']}")

#         await client.close()

#     asyncio.run(main())