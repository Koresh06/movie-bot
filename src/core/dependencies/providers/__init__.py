from src.core.dependencies.providers.base import BaseAppProvider
from src.core.dependencies.providers.mediator import MediatorProvider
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
        MediatorProvider(),
        TgBotProvider(),
    )