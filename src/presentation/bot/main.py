import asyncio
import logging

from aiohttp import web
from aiohttp.web import Application
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand, BotCommandScopeDefault
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiogram_dialog import setup_dialogs
from dishka import make_async_container
from dishka.integrations.aiogram import AiogramProvider, setup_dishka

from src.utils.logger import setup_logging
from src.core.config import settings
from src.core.dependencies.providers import make_base_providers
from src.presentation.bot.middlewares.setup import setup_middlewares
from src.presentation.bot.modules import get_all_dialogs, get_all_routers
from src.presentation.bot.shutdown import on_shutdown
from src.presentation.bot.startup import on_startup


logger = logging.getLogger(__name__)


async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="/start", description="Старт"),
    ]
    await bot.set_my_commands(commands, BotCommandScopeDefault())


async def create_app():
    setup_logging()

    container = make_async_container(
        *make_base_providers(),
        AiogramProvider(),
    )

    bot: Bot = await container.get(Bot)
    dp: Dispatcher = await container.get(Dispatcher)

    setup_dishka(container=container, router=dp, auto_inject=True)

    dp.include_routers(*get_all_routers())
    # dp.include_routers(*get_all_dialogs())

    setup_middlewares(dp=dp)
    setup_dialogs(dp)

    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    app = Application()

    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=settings.bot.secret_token,
    )
    webhook_requests_handler.register(
        app,
        path=settings.bot.webhook_route,
    )

    setup_application(app, dp, bot=bot)
    return app



if __name__ == "__main__":
    logger.info("Starting bot")

    app = asyncio.run(create_app())
    web.run_app(
        app,
        host=settings.bot.web_server_host,
        port=settings.bot.web_server_port,
    )
