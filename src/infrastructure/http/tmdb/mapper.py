from datetime import date
from typing import Any, Dict

from src.domain.entities.movie import Movie


TMDB_POSTER_BASE_URL = "https://image.tmdb.org/t/p/w500"


class TmdbMovieMapper:
    @staticmethod
    def to_movie(data: Dict[str, Any]) -> Movie:
        return Movie(
            external_id=f"tmdb:{data['id']}",
            title=data.get("title") or data.get("original_title"),
            description=data.get("overview") or None,
            year=TmdbMovieMapper._parse_year(data.get("release_date")),
            genres=[],  # genre_ids → позже можно мапить через справочник
            poster_url=TmdbMovieMapper._poster_url(data.get("poster_path")),
            release_date=TmdbMovieMapper._parse_release_date(
                data.get("release_date")
            ),
        )

    @staticmethod
    def from_search_item(data: Dict[str, Any]) -> Movie:
        return Movie(
            external_id=f"tmdb:{data['id']}",
            title=data.get("title") or data.get("original_title"),
            description=data.get("overview") or None,
            year=TmdbMovieMapper._parse_year(data.get("release_date")),
            genres=[],  # genre_ids можно позже
            poster_url=TmdbMovieMapper._poster_url(data.get("poster_path")),
            release_date=TmdbMovieMapper._parse_release_date(
                data.get("release_date")
            ),
        )


    @staticmethod
    def _poster_url(path: str | None) -> str | None:
        if not path:
            return None
        return f"{TMDB_POSTER_BASE_URL}{path}"

    @staticmethod
    def _parse_year(raw: str | None) -> int:
        if not raw:
            return 0
        return int(raw.split("-")[0])

    @staticmethod
    def _parse_release_date(raw: str | None) -> date:
        if not raw:
            return date.today()
        try:
            return date.fromisoformat(raw)
        except ValueError:
            return date.today()
