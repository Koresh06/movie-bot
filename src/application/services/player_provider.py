from abc import ABC, abstractmethod


class BaseMovieEmbedProvider(ABC):
    @abstractmethod
    async def get_movie_embed(self) -> str:
        ...

    @abstractmethod
    async def get_tv_embed(
        self,
        *,
        season: int,
        episode: int,
    ) -> str:
        ...
