from chuck_norris_mcp.models import WalkerEpisode
from chuck_norris_mcp.walker import generate_speech, get_episode, get_quote


def test_get_episode_random():
    ep = get_episode()
    assert isinstance(ep, WalkerEpisode)
    assert ep.title != ""
    assert ep.season >= 1


def test_get_episode_by_season():
    ep = get_episode(season=1)
    assert isinstance(ep, WalkerEpisode)
    assert ep.season == 1


def test_get_episode_by_season_and_number():
    ep = get_episode(season=1, episode=1)
    assert isinstance(ep, WalkerEpisode)
    assert ep.title == "One Riot, One Ranger"


def test_get_episode_not_found():
    result = get_episode(season=99, episode=99)
    assert isinstance(result, str)
    assert "not found" in result


def test_get_episode_season_not_found():
    result = get_episode(season=99)
    assert isinstance(result, str)
    assert "No episodes found" in result


def test_get_quote():
    quote = get_quote()
    assert isinstance(quote, str)
    assert len(quote) > 0


def test_generate_speech():
    speech = generate_speech("justice")
    assert isinstance(speech, str)
    assert "justice" in speech


def test_generate_speech_custom_topic():
    speech = generate_speech("pizza delivery")
    assert "pizza delivery" in speech
