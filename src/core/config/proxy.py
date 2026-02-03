from pydantic_settings import BaseSettings


class ProxySettings(BaseSettings):
    enabled: bool = False
    url: str | None = None
    timeout: float = 15.0