from aiogram import F
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.text import Const, Format
from aiogram_dialog.widgets.kbd import Cancel, Back, Select, ScrollingGroup
from aiogram_dialog.widgets.input import TextInput

from src.presentation.bot.modules.user.search_movie.getters import getter_movies
from src.presentation.bot.modules.user.search_movie.handlers import (
    on_input_error,
    success_movie_search_handler,
)
from src.presentation.bot.modules.user.search_movie.states import MovieSearchStates
from src.presentation.bot.modules.user.search_movie.validate import validate_search_query


search_movie_dialog = Dialog(
    Window(
        Const("🔍 Введите название фильма"),
        TextInput(
            id="search_query",
            type_factory=validate_search_query,
            on_success=success_movie_search_handler,
            on_error=on_input_error,
        ),
        Cancel(Const("⬅️ Назад")),
        state=MovieSearchStates.enter_query,
    ),
    Window(
        Const("Фильмы не нашлись! Попробуйте ещё раз", when=~F["items"]),
        Const("🎬 Найдено:", when="items"),
        ScrollingGroup(
            Select(
                Format("{item.title} ({item.year})"),
                id="movie_select",
                item_id_getter=lambda item: item.uuid,
                items="items",
            ),
            id="scroll_items",
            width=1,
            height=10,
            hide_on_single_page=True,
            when="items",
        ),
        Back(Const("⬅️ Назад")),
        state=MovieSearchStates.results,
        getter=getter_movies,
    )
)
