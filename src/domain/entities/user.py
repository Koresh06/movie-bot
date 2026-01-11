from dataclasses import dataclass

from .base import Entity


@dataclass(kw_only=True)
class User(Entity):
    tg_id: int
    first_name: str
    username: str | None
    last_name: str | None