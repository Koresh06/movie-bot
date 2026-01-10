from aiogram import Router
from aiogram_dialog import Dialog

from .test import router


def get_all_routers() -> list[Router]:
    return [
        router
    ]


def get_all_dialogs() -> list[Dialog]:
    return [
        
    ]