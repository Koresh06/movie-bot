from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, User
from aiogram_dialog import DialogManager
from dishka.integrations.aiogram import FromDishka

from src.application.use_cases.user.create import CreateUserRequest
from src.application.use_cases.user.get_by_tg_id import GetUserByTgIdRequest
from src.application.mediator import Mediator
from src.presentation.bot.modules.user.main_menu.states import MainMenuStates


router = Router()


@router.message(CommandStart())
async def start_handler(
    message: Message,
    dialog_manager: DialogManager,
    mediator: FromDishka[Mediator],
) -> None:
    user: User = message.from_user # type: ignore

    current_user = await mediator.handle(
        GetUserByTgIdRequest(tg_id=user.id)
    )

    if current_user:
        await message.answer("Привет! Ты уже зарегистрирован!")
        await dialog_manager.start(state=MainMenuStates.start)
        return

    await mediator.handle(
        CreateUserRequest(
            tg_id=user.id,
            first_name=user.first_name,
            username=user.username,
            last_name=user.last_name,
        )
    )

    await message.answer("Привет! Ты зарегистрирован!")
    await dialog_manager.start(state=MainMenuStates.start)
