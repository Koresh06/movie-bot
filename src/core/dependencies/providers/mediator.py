from dishka import Provider, provide, Scope

from src.application.mediator import Mediator


from src.application.use_cases.user.create import CreateUserRequest, CreateUserUseCase
from src.application.use_cases.user.get_by_tg_id import GetUserByTgIdRequest, GetUserByTgIdUseCase

from src.application.use_cases.movie.search import SearchMoviesRequest, SearchMoviesUseCase
from src.application.use_cases.movie.get_new import GetNewMoviesRequest, GetNewMoviesUseCase
from src.application.use_cases.movie.get_player_url import GetMoviePlayerRequest, GetMoviePlayerUrlUseCase


class MediatorProvider(Provider):
    scope = Scope.REQUEST

    @provide
    def mediator(
        self,
        create_user_uc: CreateUserUseCase,
        get_user_by_tg_id_uc: GetUserByTgIdUseCase,
        search_movies_uc: SearchMoviesUseCase,
        get_new_movies_uc: GetNewMoviesUseCase,
        get_movie_player_url_uc: GetMoviePlayerUrlUseCase,
    ) -> Mediator:
        mediator = Mediator()

        # users
        mediator.register(CreateUserRequest, create_user_uc)
        mediator.register(GetUserByTgIdRequest, get_user_by_tg_id_uc)

        # movies
        mediator.register(SearchMoviesRequest, search_movies_uc)
        mediator.register(GetNewMoviesRequest, get_new_movies_uc)
        mediator.register(GetMoviePlayerRequest, get_movie_player_url_uc)

        return mediator