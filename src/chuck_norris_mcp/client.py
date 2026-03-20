from __future__ import annotations

import httpx

from .fallback import FallbackStore
from .models import Joke

BASE_URL = "https://api.chucknorris.io"


class ChuckNorrisClient:
    def __init__(self) -> None:
        self._http = httpx.AsyncClient(base_url=BASE_URL, timeout=5.0)

    async def get_random_joke(self, category: str | None = None) -> Joke:
        try:
            params = {}
            if category:
                params["category"] = category
            resp = await self._http.get("/jokes/random", params=params)
            resp.raise_for_status()
            data = resp.json()
            return Joke(
                id=data["id"],
                value=data["value"],
                url=data.get("url", ""),
                categories=data.get("categories", []),
            )
        except (httpx.HTTPError, KeyError):
            return FallbackStore.get_random(category)

    async def search_jokes(self, query: str) -> list[Joke]:
        try:
            resp = await self._http.get("/jokes/search", params={"query": query})
            resp.raise_for_status()
            data = resp.json()
            return [
                Joke(
                    id=j["id"],
                    value=j["value"],
                    url=j.get("url", ""),
                    categories=j.get("categories", []),
                )
                for j in data.get("result", [])
            ]
        except (httpx.HTTPError, KeyError):
            return FallbackStore.search(query)

    async def list_categories(self) -> list[str]:
        try:
            resp = await self._http.get("/jokes/categories")
            resp.raise_for_status()
            return resp.json()
        except (httpx.HTTPError, KeyError):
            return FallbackStore.list_categories()

    async def close(self) -> None:
        await self._http.aclose()
