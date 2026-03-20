import pytest
import httpx
import respx

from chuck_norris_mcp.server import mcp


API_JOKE = {
    "id": "test1",
    "value": "Chuck Norris can test in production.",
    "url": "https://api.chucknorris.io/jokes/test1",
    "categories": ["dev"],
}


@pytest.fixture
def api_mock():
    """Mock all API calls to return controlled responses."""
    with respx.mock:
        respx.get("https://api.chucknorris.io/jokes/random").mock(
            return_value=httpx.Response(200, json=API_JOKE)
        )
        respx.get("https://api.chucknorris.io/jokes/search").mock(
            return_value=httpx.Response(
                200, json={"total": 1, "result": [API_JOKE]}
            )
        )
        respx.get("https://api.chucknorris.io/jokes/categories").mock(
            return_value=httpx.Response(200, json=["dev", "science", "sport"])
        )
        yield


def _has_content(result) -> bool:
    """Check that a ToolResult has non-empty content."""
    return result.content is not None and len(result.content) > 0


@pytest.mark.asyncio
async def test_get_random_joke_tool(api_mock):
    result = await mcp.call_tool("get_random_joke", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_search_jokes_tool(api_mock):
    result = await mcp.call_tool("search_jokes", {"query": "test"})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_list_categories_tool(api_mock):
    result = await mcp.call_tool("list_categories", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_get_joke_by_category_tool(api_mock):
    result = await mcp.call_tool("get_joke_by_category", {"category": "dev"})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_get_martial_arts_info_all(api_mock):
    result = await mcp.call_tool("get_martial_arts_info", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_get_martial_arts_info_specific(api_mock):
    result = await mcp.call_tool("get_martial_arts_info", {"name": "karate"})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_battle_chuck_norris_tool(api_mock):
    result = await mcp.call_tool(
        "battle_chuck_norris",
        {"challenger_name": "Test Challenger", "martial_art": "Karate"},
    )
    assert _has_content(result)


@pytest.mark.asyncio
async def test_get_filmography_tool(api_mock):
    result = await mcp.call_tool("get_filmography", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_get_acting_career_info_tool(api_mock):
    result = await mcp.call_tool("get_acting_career_info", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_get_walker_episode_tool(api_mock):
    result = await mcp.call_tool("get_walker_episode", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_walker_quote_tool(api_mock):
    result = await mcp.call_tool("walker_quote", {})
    assert _has_content(result)


@pytest.mark.asyncio
async def test_walker_quote_with_topic_tool(api_mock):
    result = await mcp.call_tool("walker_quote", {"topic": "justice"})
    assert _has_content(result)
