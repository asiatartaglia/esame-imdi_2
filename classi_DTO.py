import datetime
from dataclasses import dataclass


@dataclass
class Film:
    id: str
    title: str
    year: int
    date_published: datetime
    duration: int
    country: str
    worlwide_gross_income: str
    languages: str
    production_company: str

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return self.id == other.id

    def __str__(self):
        return f"{self.title} ({self.duration})"


@dataclass
class Voto:
    movie_id: str
    avg_rating: float
    total_votes: int
    median_rating: int

    def __hash__(self):
        return hash(self.movie_id)

    def __eq__(self, other):
        return self.movie_idD == other.movie_id

    def __str__(self):
        return f"{self.avg_rating} ({self.total_votes})"

@dataclass
class Attore:
    id: str
    name: str
    height: int
    date_of_birth: datetime
    known_for_movies: str

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return self.id == other.id

    def __str__(self):
        return f"{self.name} ({self.known_for_movies})"

