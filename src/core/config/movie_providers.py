from pydantic_settings import BaseSettings


class KinopoiskSettings(BaseSettings):
    api_key: str = "your_api_key"


class OmdbSettings(BaseSettings):
    api_key: str = "your_api_key"


class TmdbSettings(BaseSettings):
    api_key: str = "your_api_key"


class MovieProvidersSettings(BaseSettings):
    kinopoisk: KinopoiskSettings = KinopoiskSettings()
    omdb: OmdbSettings = OmdbSettings()
    tmdb: TmdbSettings = TmdbSettings()
