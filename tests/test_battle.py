import pytest

from chuck_norris_mcp.battle import simulate_battle
from chuck_norris_mcp.models import BattleResult


@pytest.mark.parametrize(
    "challenger,art",
    [
        ("Batman", "Tang Soo Do"),
        ("Superman", "Brazilian Jiu-Jitsu"),
        ("The Hulk", "Chun Kuk Do"),
        ("Iron Man", "Taekwondo"),
        ("Thor", "Karate"),
        ("Wolverine", "Judo"),
    ],
)
def test_chuck_always_wins(challenger, art):
    result = simulate_battle(challenger, art)
    assert isinstance(result, BattleResult)
    assert result.winner == "Chuck Norris"
    assert result.challenger == challenger
    assert result.martial_art_used != ""
    assert result.outcome != ""
    assert result.chuck_quote != ""


def test_invalid_martial_art_returns_error():
    result = simulate_battle("Batman", "Ninjutsu")
    assert isinstance(result, str)
    assert "Invalid martial art" in result


def test_martial_art_appears_in_narrative():
    result = simulate_battle("Darth Vader", "Karate")
    assert isinstance(result, BattleResult)
    assert "Karate" in result.martial_art_used


def test_blank_challenger_gets_default():
    result = simulate_battle("", "Judo")
    assert isinstance(result, BattleResult)
    assert result.challenger == "an unnamed challenger"


def test_case_insensitive_martial_art():
    result = simulate_battle("Test", "tang soo do")
    assert isinstance(result, BattleResult)
    assert result.winner == "Chuck Norris"
