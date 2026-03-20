from __future__ import annotations

import json
from pathlib import Path

from .models import FilmEntry

_DATA_DIR = Path(__file__).parent / "data"

_filmography: list[dict] | None = None


def _load_filmography() -> list[dict]:
    global _filmography
    if _filmography is None:
        with open(_DATA_DIR / "filmography.json", encoding="utf-8") as f:
            _filmography = json.load(f)
    return _filmography


def get_filmography(
    decade: int | None = None,
    type_filter: str | None = None,
) -> list[FilmEntry]:
    entries = _load_filmography()
    results = []
    for e in entries:
        if decade is not None:
            decade_start = (decade // 10) * 10
            if not (decade_start <= e["year"] < decade_start + 10):
                continue
        if type_filter is not None and e["type"] != type_filter.lower():
            continue
        results.append(
            FilmEntry(
                title=e["title"],
                year=e["year"],
                type=e["type"],
                role=e["role"],
                fun_fact=e.get("fun_fact", ""),
            )
        )
    return results


def get_career_info() -> dict:
    return {
        "name": "Carlos Ray 'Chuck' Norris",
        "born": "March 10, 1940",
        "birthplace": "Ryan, Oklahoma, USA",
        "bio": (
            "Chuck Norris is an American martial artist, actor, film producer, and screenwriter. "
            "He is a martial arts expert who holds black belts in Tang Soo Do, Brazilian Jiu-Jitsu, "
            "and several other martial arts. After serving in the United States Air Force, he began "
            "his acting career in the 1960s and became one of the biggest action stars of the 1980s and 1990s."
        ),
        "career_highlights": [
            "Won the Professional Middleweight Karate champion title (1968-1974)",
            "Fought Bruce Lee in Way of the Dragon (1972)",
            "Starred in Missing in Action series (1984-1988)",
            "Led Walker, Texas Ranger for 8 seasons (1993-2001)",
            "Became an internet meme phenomenon with 'Chuck Norris facts'",
            "Founded his own martial art: Chun Kuk Do",
            "Awarded honorary Texas Ranger status",
        ],
        "awards": [
            "Martial Arts History Museum Hall of Fame",
            "Golden Lifetime Achievement Award from the World Karate Union",
            "8th degree black belt grand master in Taekwondo",
            "Honorary United States Marine",
            "Veteran of the Year (2001)",
        ],
        "famous_roles": [
            "Colt in Way of the Dragon (1972)",
            "Colonel James Braddock in Missing in Action (1984)",
            "Major Scott McCoy in The Delta Force (1986)",
            "Cordell Walker in Walker, Texas Ranger (1993-2001)",
            "Booker in The Expendables 2 (2012)",
        ],
    }
