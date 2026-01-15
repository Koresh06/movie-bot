from datetime import date
from typing import Any, Dict
from uuid import UUID

from src.domain.entities.movie import Movie


class OmdbMovieMapper:
    @staticmethod
    def to_movie(data: Dict[str, Any]) -> Movie:
        return Movie(
            external_id=data["imdbID"],
            title=data["Title"],
            description=data.get("Plot") if data.get("Plot") != "N/A" else None,
            year=int(data["Year"]),
            genres=OmdbMovieMapper._parse_genres(data.get("Genre")),
            poster_url=data.get("Poster") if data.get("Poster") != "N/A" else None,
            release_date=OmdbMovieMapper._parse_release_date(
                data.get("Released")
            ),
        )

    @staticmethod
    def from_search_item(
        item: Dict[str, Any],
    ) -> Movie:
        return Movie(
            external_id=item["imdbID"],
            title=item["Title"],
            description=None,
            year=int(item["Year"]),
            genres=[],
            poster_url=item.get("Poster") if item.get("Poster") != "N/A" else None,
            release_date=date(int(item["Year"]), 1, 1),
        )


    @staticmethod
    def _parse_genres(raw: str | None) -> list[str]:
        if not raw or raw == "N/A":
            return []
        return [g.strip() for g in raw.split(",")]

    @staticmethod
    def _parse_release_date(raw: str | None) -> date:
        """
        OMDb format: '25 May 1977'
        """
        if not raw or raw == "N/A":
            return date.today()

        try:
            return date.fromisoformat(
                OmdbMovieMapper._normalize_date(raw)
            )
        except Exception:
            return date.today()

    @staticmethod
    def _normalize_date(raw: str) -> str:
        """
        '25 May 1977' -> '1977-05-25'
        """
        from datetime import datetime

        return datetime.strptime(raw, "%d %b %Y").date().isoformat()
