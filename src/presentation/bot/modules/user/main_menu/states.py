from aiogram.fsm.state import StatesGroup, State


class MainMenuStates(StatesGroup):
    start = State()
    search_films = State()
    search_by_code = State()
    new_films = State()
    favorite_films = State()
    help = State()