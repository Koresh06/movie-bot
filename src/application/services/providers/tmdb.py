from src.domain.entities.movie import Movie
from src.application.services.providers.base import ExternalMovieProvider
from src.infrastructure.http.tmdb.client import TmdbClient
from src.infrastructure.http.tmdb.mapper import TmdbMovieMapper


class TmdbMovieProvider(ExternalMovieProvider):
    def __init__(self, client: TmdbClient):
        self.client = client

    async def search(self, query: str) -> list[Movie]:
        search_data = await self.client.search(query)

        movies: list[Movie] = []

        for item in search_data.get("results", []):
            movie = TmdbMovieMapper.from_search_item(item)
            movies.append(movie)

        return movies


