from dishka import Provider, provide, Scope
from redis.asyncio import Redis

from src.application.services.cache.base import BaseCacheService
from src.application.services.cache.redis import MovieCacheService


class ServicesProvider(Provider):
    scope = Scope.REQUEST

    @provide
    def movie_cache(
        self,
        redis: Redis,
    ) -> BaseCacheService:
        return MovieCacheService(redis=redis)

