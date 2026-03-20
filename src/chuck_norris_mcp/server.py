from __future__ import annotations

import json
from dataclasses import asdict

from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse

from . import acting, battle, battle_chat, chat, martial_arts, walker
from .client import ChuckNorrisClient
from .ui import HTML

mcp = FastMCP("chuck-norris")


@mcp.custom_route("/", methods=["GET"])
async def ui(request: Request) -> HTMLResponse:
    return HTMLResponse(HTML)


@mcp.custom_route("/api/battle-chat", methods=["POST"])
async def battle_chat_endpoint(request: Request) -> JSONResponse:
    body = await request.json()
    result = await battle_chat.chat_battle(
        challenger=body.get("challenger", ""),
        martial_art=body.get("martial_art", ""),
        messages=body.get("messages", []),
        user_message=body.get("user_message", ""),
    )
    return JSONResponse(result)


@mcp.custom_route("/api/chat", methods=["POST"])
async def chat_endpoint(request: Request) -> JSONResponse:
    body = await request.json()
    result = await chat.chat(
        context=body.get("context", ""),
        messages=body.get("messages", []),
        user_message=body.get("user_message", ""),
    )
    return JSONResponse(result)

_client = ChuckNorrisClient()


# --- Joke tools ---


@mcp.tool()
async def get_random_joke(category: str | None = None) -> dict:
    """Get a random Chuck Norris joke. Optionally filter by category."""
    joke = await _client.get_random_joke(category)
    return asdict(joke)


@mcp.tool()
async def search_jokes(query: str) -> list[dict]:
    """Search Chuck Norris jokes by query string."""
    jokes = await _client.search_jokes(query)
    return [asdict(j) for j in jokes]


@mcp.tool()
async def list_categories() -> list[str]:
    """List all available Chuck Norris joke categories."""
    return await _client.list_categories()


@mcp.tool()
async def get_joke_by_category(category: str) -> dict:
    """Get a random Chuck Norris joke from a specific category."""
    joke = await _client.get_random_joke(category)
    return asdict(joke)


# --- Martial arts tools ---


@mcp.tool()
async def get_martial_arts_info(name: str | None = None) -> dict | list[dict]:
    """Get info about a martial art by name, or list all martial arts if no name is given. Includes Chuck Norris's real credentials."""
    if name:
        art = martial_arts.get_info(name)
        if art is None:
            all_names = [a.name for a in martial_arts.list_all()]
            return {"error": f"Martial art '{name}' not found. Available: {', '.join(all_names)}"}
        return asdict(art)
    return [asdict(a) for a in martial_arts.list_all()]


# --- Battle tool ---


@mcp.tool()
async def battle_chuck_norris(challenger_name: str, martial_art: str) -> dict:
    """Battle Chuck Norris! You must choose one of Chuck's martial arts as your fighting style. Chuck always wins.

    Available martial arts: Tang Soo Do, Brazilian Jiu-Jitsu, Chun Kuk Do, Taekwondo, Karate, Judo.
    """
    result = battle.simulate_battle(challenger_name, martial_art)
    if isinstance(result, str):
        return {"error": result}
    return asdict(result)


# --- Acting career tools ---


@mcp.tool()
async def get_filmography(
    decade: int | None = None,
    type_filter: str | None = None,
) -> list[dict]:
    """Get Chuck Norris's filmography. Optionally filter by decade (e.g. 1980) or type ('movie' or 'tv')."""
    entries = acting.get_filmography(decade, type_filter)
    return [asdict(e) for e in entries]


@mcp.tool()
async def get_acting_career_info() -> dict:
    """Get an overview of Chuck Norris's acting career: bio, highlights, awards, and famous roles."""
    return acting.get_career_info()


# --- Walker Texas Ranger tools ---


@mcp.tool()
async def get_walker_episode(
    season: int | None = None,
    episode: int | None = None,
) -> dict:
    """Get info about a Walker, Texas Ranger episode. Returns a random episode if no season/episode specified."""
    result = walker.get_episode(season, episode)
    if isinstance(result, str):
        return {"error": result}
    return asdict(result)


@mcp.tool()
async def walker_quote(topic: str | None = None) -> dict:
    """Get an iconic Walker, Texas Ranger quote. If a topic is provided, generates a Walker-style justice speech about it."""
    if topic:
        return {"speech": walker.generate_speech(topic), "topic": topic}
    return {"quote": walker.get_quote()}


def main() -> None:
    """Run the MCP server over stdio."""
    mcp.run(transport="stdio")


def main_http() -> None:
    """Run the MCP server over HTTP."""
    import os
    port = int(os.environ.get("PORT", "8000"))
    mcp.run(transport="streamable-http", host="0.0.0.0", port=port)
