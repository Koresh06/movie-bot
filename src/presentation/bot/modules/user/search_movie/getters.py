from aiogram_dialog import DialogManager


async def getter_movies(dialog_manager: DialogManager, **kwargs) -> dict:
    return {
        "items": dialog_manager.dialog_data["movies"],
    }