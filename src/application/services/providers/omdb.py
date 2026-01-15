from src.domain.entities.movie import Movie
from src.application.services.providers.base import ExternalMovieProvider
from src.infrastructure.http.omdb.client import OmdbClient
from src.infrastructure.http.omdb.mapper import OmdbMovieMapper


class OmdbMovieProvider(ExternalMovieProvider):
    def __init__(self, client: OmdbClient):
        self.client = client

    async def search(self, query: str) -> list[Movie]:
        search_data = await self.client.search(query)

        movies: list[Movie] = []

        for item in search_data.get("Search", []):
            short_movie = OmdbMovieMapper.from_search_item(item)

            full_data = await self.client.get_by_id(
                imdb_id=short_movie.external_id
            )

            movie = OmdbMovieMapper.to_movie(full_data)
            movies.append(movie)

        return movies

