import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from aiogram_dialog import setup_dialogs
from dishka import make_async_container
from dishka.integrations.aiogram import AiogramProvider, setup_dishka

from src.core.dependencies.providers import make_base_providers
from src.presentation.bot.middlewares.setup import setup_middlewares
from src.presentation.bot.modules import get_all_dialogs, get_all_routers
from src.utils.logger import setup_logging


logger = logging.getLogger(__name__)


async def main():
    setup_logging()

    container = make_async_container(
        *make_base_providers(),
        AiogramProvider(),
    )

    bot: Bot = await container.get(Bot)
    dp: Dispatcher = await container.get(Dispatcher)

    setup_dishka(container=container, router=dp, auto_inject=True)

    commands = [BotCommand(command="/start", description="Старт")]
    await bot.set_my_commands(commands)

    dp.include_routers(*get_all_routers())
    dp.include_routers(*get_all_dialogs())

    setup_middlewares(dp=dp)
    setup_dialogs(dp)

    await bot.delete_webhook(drop_pending_updates=True)

    try:
        logger.info("🤖 Бот запущен…")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        logger.info("🧹 Бот остановлен.")


if __name__ == "__main__":
    asyncio.run(main())
