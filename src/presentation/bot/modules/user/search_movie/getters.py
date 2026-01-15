from aiogram_dialog import DialogManager

from src.application.dtos.movie import MovieDTO


async def getter_movies(dialog_manager: DialogManager, **kwargs) -> dict:
    return {
        "items": dialog_manager.dialog_data["movies"],
    }


async def getter_movie_detail(dialog_manager: DialogManager, **kwargs):
    movie: MovieDTO = dialog_manager.dialog_data["selected_movie"]

    return {
        "title": movie.title,
        "year": movie.year,
        "description": movie.description or "Описание отсутствует",
        "poster": movie.poster_url,
        "watch_url": dialog_manager.dialog_data["player_url"],
    }
