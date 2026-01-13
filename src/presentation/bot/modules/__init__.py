from aiogram import Router
from aiogram_dialog import Dialog


from src.presentation.bot.modules.user.main_menu.routers import router as main_menu_router

from src.presentation.bot.modules.user.main_menu.dialogs import main_menu_dialog
from src.presentation.bot.modules.user.search_movie.dialogs import search_movie_dialog


def get_all_routers() -> list[Router]:
    return [
        main_menu_router,
    ]


def get_all_dialogs() -> list[Dialog]:
    return [
        main_menu_dialog,
        search_movie_dialog,
    ]