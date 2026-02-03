from typing import Protocol

from src.application.services.player_provider import BaseMovieEmbedProvider



class MoviePlayerProviderFactory(Protocol):
    def __call__(
        self,
        *,
        external_id: str,
    ) -> BaseMovieEmbedProvider: ...
