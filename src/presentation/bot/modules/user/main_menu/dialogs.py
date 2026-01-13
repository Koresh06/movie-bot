from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.text import Format, Const
from aiogram_dialog.widgets.kbd import Start, Row
from aiogram_dialog.widgets.markup.reply_keyboard import ReplyKeyboardFactory

from src.presentation.bot.modules.user.search_movie.states import MovieSearchStates

from .states import MainMenuStates


main_menu_dialog = Dialog(
    Window(
        Const("Привет 👋🏻 Я помогу тебе найти и посмотреть любую новинку кино!"),
        Row(
            Start(Const("Поиск фильмов"), id="search_films", state=MovieSearchStates.enter_query),
            Start(Const("Фильм по коду"), id="search_by_code", state=MainMenuStates.search_by_code),
        ),
        Row(
            Start(Const("Новинки"), id="new_films", state=MainMenuStates.new_films),
            Start(Const("Избранное"), id="favorite_films", state=MainMenuStates.favorite_films),
            Start(Const("Помощь"), id="help", state=MainMenuStates.help),
        ),
        state=MainMenuStates.start,
        markup_factory=ReplyKeyboardFactory(
            one_time_keyboard=True,
            resize_keyboard=True,
        ),
    ),
)
