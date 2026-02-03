from dishka import Provider, provide, Scope

from src.application.factories.player_provider_factory import MoviePlayerProviderFactory
from src.application.services.cache.base import BaseCacheService
from src.application.services.providers.base import ExternalMovieProvider
from src.application.use_cases.movie.get_new import GetNewMoviesUseCase
from src.application.use_cases.movie.get_player_url import GetMoviePlayerUrlUseCase
from src.application.use_cases.movie.search import SearchMoviesUseCase
from src.application.use_cases.user.create import CreateUserUseCase
from src.application.use_cases.user.get_by_tg_id import GetUserByTgIdUseCase

from src.infrastructure.database.transaction_manager.base import TransactionManager
from src.infrastructure.repositories.movie.base import BaseMovieRepository
from src.infrastructure.repositories.user.base import BaseUserRepository


class UseCasesProvider(Provider):
    scope = Scope.REQUEST

    @provide
    def register_user_use_case(
        self,
        user_repository: BaseUserRepository,
        transaction_manager: TransactionManager,
    ) -> CreateUserUseCase:
        return CreateUserUseCase(
            user_repository=user_repository,
            transaction_manager=transaction_manager,
        )

    @provide
    def get_user_by_tg_id_use_case(
        self,
        user_repository: BaseUserRepository,
    ) -> GetUserByTgIdUseCase:
        return GetUserByTgIdUseCase(user_repository=user_repository)

    @provide
    def sersh_movies_use_case(
        self,
        movie_repository: BaseMovieRepository,
        external_movie_provider: ExternalMovieProvider,
        cache_service: BaseCacheService,
        tansaction_manager: TransactionManager
    ) -> SearchMoviesUseCase:
        return SearchMoviesUseCase(
            movie_repository=movie_repository,
            external_movie_provider=external_movie_provider,
            cache_service=cache_service,
            transaction_manager=tansaction_manager,
        )

    @provide
    def get_new_movies_use_case(
        self,
        movie_repository: BaseMovieRepository,
    ) -> GetNewMoviesUseCase:
        return GetNewMoviesUseCase(movie_repository=movie_repository)


    @provide
    def get_movie_player_uc(
        self,
        movie_repository: BaseMovieRepository,
        player_provider_factory: MoviePlayerProviderFactory,
    ) -> GetMoviePlayerUrlUseCase:
        return GetMoviePlayerUrlUseCase(
            movie_repository=movie_repository,
            player_provider_factory=player_provider_factory
        )