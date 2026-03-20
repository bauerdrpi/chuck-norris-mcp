import pytest
import httpx
import respx

from chuck_norris_mcp.client import ChuckNorrisClient


@pytest.fixture
def client():
    return ChuckNorrisClient()


@pytest.mark.asyncio
@respx.mock
async def test_get_random_joke_success(client):
    respx.get("https://api.chucknorris.io/jokes/random").mock(
        return_value=httpx.Response(
            200,
            json={
                "id": "abc123",
                "value": "Chuck Norris can divide by zero.",
                "url": "https://api.chucknorris.io/jokes/abc123",
                "categories": ["science"],
            },
        )
    )
    joke = await client.get_random_joke()
    assert joke.id == "abc123"
    assert joke.value == "Chuck Norris can divide by zero."
    assert joke.categories == ["science"]


@pytest.mark.asyncio
@respx.mock
async def test_get_random_joke_fallback_on_error(client):
    respx.get("https://api.chucknorris.io/jokes/random").mock(
        return_value=httpx.Response(500)
    )
    joke = await client.get_random_joke()
    assert joke.id.startswith("fb")
    assert "Chuck Norris" in joke.value


@pytest.mark.asyncio
@respx.mock
async def test_search_jokes_success(client):
    respx.get("https://api.chucknorris.io/jokes/search").mock(
        return_value=httpx.Response(
            200,
            json={
                "total": 1,
                "result": [
                    {
                        "id": "xyz",
                        "value": "Chuck Norris can divide by zero.",
                        "url": "",
                        "categories": [],
                    }
                ],
            },
        )
    )
    jokes = await client.search_jokes("divide")
    assert len(jokes) == 1
    assert "divide" in jokes[0].value


@pytest.mark.asyncio
@respx.mock
async def test_search_jokes_fallback(client):
    respx.get("https://api.chucknorris.io/jokes/search").mock(
        return_value=httpx.Response(500)
    )
    jokes = await client.search_jokes("divide")
    assert isinstance(jokes, list)


@pytest.mark.asyncio
@respx.mock
async def test_list_categories_success(client):
    respx.get("https://api.chucknorris.io/jokes/categories").mock(
        return_value=httpx.Response(200, json=["dev", "animal", "science"])
    )
    cats = await client.list_categories()
    assert "dev" in cats
    assert "science" in cats


@pytest.mark.asyncio
@respx.mock
async def test_list_categories_fallback(client):
    respx.get("https://api.chucknorris.io/jokes/categories").mock(
        return_value=httpx.Response(500)
    )
    cats = await client.list_categories()
    assert isinstance(cats, list)
    assert len(cats) > 0
