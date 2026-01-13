from typing import Any
from dishka.integrations.aiogram_dialog import inject
from dishka.integrations.aiogram import FromDishka
from aiogram.types import Message
from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.input import ManagedTextInput

from src.application.dtos.movie import MovieDTO
from src.application.mediator import Mediator
from src.application.use_cases.movie.search import SearchMoviesRequest
from src.domain.entities import movie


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

