from src.core.dependencies.providers.base import BaseAppProvider
from src.core.dependencies.providers.clients import ExternalClientsProvider
from src.core.dependencies.providers.mediator import MediatorProvider
from src.core.dependencies.providers.player import PlayerProviderProvider
from src.core.dependencies.providers.provider import ExternalMovieProvidersProvider
from src.core.dependencies.providers.repositories import RepositoriesProvider
from src.core.dependencies.providers.services import ServicesProvider
from src.core.dependencies.providers.use_cases import UseCasesProvider
from src.core.dependencies.providers.tg_bot import TgBotProvider


def make_base_providers():
    return (
        BaseAppProvider(),
        RepositoriesProvider(),
        ServicesProvider(),
        UseCasesProvider(),
        ExternalClientsProvider(),
        ExternalMovieProvidersProvider(),
        MediatorProvider(),
        TgBotProvider(),
        PlayerProviderProvider()
    )