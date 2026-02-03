from typing import Dict, Any
import httpx


class BaseVidSrcClient:
    BASE_URL = "https://vidsrc-embed.ru"

    def __init__(self, timeout: float = 10.0) -> None:
        self._client = httpx.AsyncClient(
            base_url=self.BASE_URL,
            timeout=timeout,
        )

    async def _get(
        self,
        path: str,
        *,
        params: Dict[str, Any],
    ) -> str:
        response = await self._client.get(path, params=params)
        response.raise_for_status()
        return str(response.url)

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
