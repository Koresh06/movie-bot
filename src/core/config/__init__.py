from pydantic_settings import BaseSettings, SettingsConfigDict
from src.core.config.base import Settings
from src.core.config.database import DatabaseSettings
from src.core.config.proxy import ProxySettings
from src.core.config.movie_providers import MovieProvidersSettings
from src.core.config.tg_bot import TgBotSettings


class AppSettings(BaseSettings):
    app: Settings = Settings()
    bot: TgBotSettings = TgBotSettings()
    db: DatabaseSettings = DatabaseSettings()
    proxy: ProxySettings = ProxySettings()
    movie_providers: MovieProvidersSettings = MovieProvidersSettings()

    model_config = SettingsConfigDict(
        env_file=(".env"),
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="APP_CONFIG__",
    )


settings = AppSettings()