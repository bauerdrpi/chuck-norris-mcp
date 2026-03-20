from __future__ import annotations

import json
import random
from pathlib import Path

from .models import Joke

_DATA_DIR = Path(__file__).parent / "data"


class FallbackStore:
    _jokes: list[dict] | None = None

    @classmethod
    def _load(cls) -> list[dict]:
        if cls._jokes is None:
            with open(_DATA_DIR / "fallback_jokes.json", encoding="utf-8") as f:
                cls._jokes = json.load(f)
        return cls._jokes

    @classmethod
    def get_random(cls, category: str | None = None) -> Joke:
        jokes = cls._load()
        if category:
            filtered = [j for j in jokes if category.lower() in [c.lower() for c in j["categories"]]]
            if not filtered:
                filtered = jokes
        else:
            filtered = jokes
        j = random.choice(filtered)
        return Joke(id=j["id"], value=j["value"], categories=j.get("categories", []))

    @classmethod
    def search(cls, query: str) -> list[Joke]:
        jokes = cls._load()
        q = query.lower()
        return [
            Joke(id=j["id"], value=j["value"], categories=j.get("categories", []))
            for j in jokes
            if q in j["value"].lower()
        ]

    @classmethod
    def list_categories(cls) -> list[str]:
        jokes = cls._load()
        cats: set[str] = set()
        for j in jokes:
            cats.update(j.get("categories", []))
        cats.discard("")
        return sorted(cats)
