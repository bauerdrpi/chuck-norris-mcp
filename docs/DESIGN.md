# Chuck Norris MCP Server — Design Document

## Architecture

- **Stack:** FastMCP + httpx + uv (Python 3.13+)
- **Transport:** stdio (default) and streamable-http (port 8000)
- **API:** Wraps `api.chucknorris.io` with automatic local fallback on any error/timeout

## Modules

| Module | Responsibility |
|--------|---------------|
| `server.py` | FastMCP entry point, 10 `@mcp.tool()` handlers, `main()` and `main_http()` |
| `client.py` | httpx.AsyncClient to api.chucknorris.io, 5s timeout, fallback on error |
| `fallback.py` | FallbackStore — static in-process jokes (~50), no network required |
| `models.py` | Dataclasses: Joke, BattleResult, MartialArt, FilmEntry, WalkerEpisode |
| `battle.py` | Battle simulator — martial art validation, Chuck always wins |
| `martial_arts.py` | Static dict of martial arts with Chuck's real credentials |
| `acting.py` | Filmography and career info from static JSON |
| `walker.py` | Walker Texas Ranger episodes, quotes, and justice speeches |

## Key Decisions

1. **Fallback-first resilience:** All API calls fall back to static local data on any httpx error, ensuring the server works offline.
2. **Battle invariant:** `BattleResult.winner` is hardcoded to `"Chuck Norris"` — never computed.
3. **Battle requires martial art:** Must be one of Chuck's known arts; validated against `martial_arts.get_chuck_arts()`.
4. **Static data in JSON files:** Filmography, Walker episodes, and fallback jokes stored as JSON in `src/chuck_norris_mcp/data/` for easy editing.
5. **Async throughout:** All tool handlers are async; httpx.AsyncClient used for API calls.
6. **No content filtering:** The `explicit` category from api.chucknorris.io is returned as-is.
