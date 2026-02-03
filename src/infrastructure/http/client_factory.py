import httpx
from src.core.config import settings


def create_async_http_client(
    *,
    base_url: str | None = None,
) -> httpx.AsyncClient:
    proxy_settings = settings.proxy

    proxy = None
    if proxy_settings.enabled and proxy_settings.url:
        proxy = httpx.Proxy(proxy_settings.url)

    return httpx.AsyncClient(
        base_url=httpx.URL(base_url or "https://api.themoviedb.org/3"),
        proxy=proxy,
        timeout=proxy_settings.timeout,
        follow_redirects=True,
        trust_env=False,  
    )
