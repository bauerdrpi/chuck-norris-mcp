from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Joke:
    id: str
    value: str
    url: str = ""
    categories: list[str] = field(default_factory=list)


@dataclass
class MartialArt:
    name: str
    origin: str
    description: str
    chuck_belt_rank: str | None = None


@dataclass
class BattleResult:
    winner: str = "Chuck Norris"
    challenger: str = ""
    martial_art_used: str = ""
    outcome: str = ""
    chuck_quote: str = ""


@dataclass
class FilmEntry:
    title: str
    year: int
    type: str  # "movie" or "tv"
    role: str
    fun_fact: str = ""


@dataclass
class WalkerEpisode:
    season: int
    episode: int
    title: str
    synopsis: str
    classic_moment: str = ""
