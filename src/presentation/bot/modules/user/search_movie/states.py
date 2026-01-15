from aiogram.fsm.state import StatesGroup, State


class MovieSearchStates(StatesGroup):
    enter_query = State()
    results = State()
    detail = State()
