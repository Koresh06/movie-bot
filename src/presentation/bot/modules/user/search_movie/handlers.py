from typing import Any
from uuid import UUID
from dishka.integrations.aiogram_dialog import inject
from dishka.integrations.aiogram import FromDishka
from aiogram.types import Message, CallbackQuery
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.kbd import Select
from aiogram_dialog.widgets.input import ManagedTextInput

from src.application.dtos.movie import MovieDTO
from src.application.mediator import Mediator
from src.application.use_cases.movie.get_player_url import GetMoviePlayerRequest
from src.application.use_cases.movie.search import SearchMoviesRequest


async def on_input_error(
    message: Message,
    dialog_: Any,
    dialog_manager: DialogManager,
    error_: ValueError
) -> None:
    text = str(error_)
    if not text:
        text = "❌ Ошибка ввода. Попробуйте ещё раз."
    await message.answer(text)

@inject
async def success_movie_search_handler(
    message: Message,
    widget: ManagedTextInput,
    dialog_manager: DialogManager,
    value: str,
    mediator: FromDishka[Mediator],
) -> None:
    movies: list[MovieDTO] = await mediator.handle(
        SearchMoviesRequest(query=value)
    )

    dialog_manager.dialog_data["movies"] = movies

    await dialog_manager.next()

@inject
async def on_movie_selected(
    callback: CallbackQuery,
    widget: Select,
    dialog_manager: DialogManager,
    item_id: str,
    mediator: FromDishka[Mediator],
):
    movies: list[MovieDTO] = dialog_manager.dialog_data["movies"]
    movie = next(m for m in movies if m.uuid == UUID(item_id))

    player_url: str = await mediator.handle(
        GetMoviePlayerRequest(external_id=movie.external_id)
    )

    dialog_manager.dialog_data["selected_movie"] = movie
    dialog_manager.dialog_data["player_url"] = player_url
    await dialog_manager.next()
