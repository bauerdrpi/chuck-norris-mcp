# Chuck Norris MCP Server

MCP server wrapping [api.chucknorris.io](https://api.chucknorris.io) with local fallback, martial arts info, battle simulator, acting career details, and Walker Texas Ranger tools.

## Install

```bash
uv sync
```

## Run

**Stdio** (for Claude Desktop / CLI integration):
```bash
uv run chuck-norris-mcp
```

**HTTP** (serves on `http://0.0.0.0:8000/mcp`):
```bash
uv run chuck-norris-mcp-http
```

**Dev/Inspect**:
```bash
uv run fastmcp dev src/chuck_norris_mcp/server.py
```

## Tools (10)

| Tool | Description |
|------|-------------|
| `get_random_joke` | Random joke, optional category filter |
| `search_jokes` | Search jokes by query |
| `list_categories` | List available joke categories |
| `get_joke_by_category` | Random joke from a specific category |
| `get_martial_arts_info` | Info about a martial art or list all |
| `battle_chuck_norris` | Battle Chuck Norris (he always wins) |
| `get_filmography` | Chuck's filmography, filterable by decade/type |
| `get_acting_career_info` | Career overview, bio, awards |
| `get_walker_episode` | Walker Texas Ranger episode info |
| `walker_quote` | Iconic Walker quote or justice speech |

## Test

```bash
uv run pytest tests/ -v
```
