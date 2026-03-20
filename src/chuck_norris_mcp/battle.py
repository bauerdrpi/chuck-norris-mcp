from __future__ import annotations

import random

from .martial_arts import get_chuck_arts
from .models import BattleResult

VICTORY_TEMPLATES = [
    "Using his legendary {art} skills, Chuck Norris roundhouse kicked {challenger} into next week. The shockwave registered on the Richter scale.",
    "Chuck Norris calmly assumed his {art} stance. {challenger} threw the first punch — and the last, because Chuck caught it and used a {art} counter-throw that sent {challenger} into orbit.",
    "{challenger} thought they could challenge Chuck Norris at {art}? Chuck didn't even need to remove his cowboy hat. One perfectly executed {art} technique later, {challenger} was reconsidering all life choices.",
    "The battle between Chuck Norris and {challenger} lasted exactly 0.3 seconds. Chuck's {art} training kicked in — literally — and {challenger} was last seen somewhere over the Pacific Ocean.",
    "Chuck Norris demonstrated why he's the grandmaster of {art} by defeating {challenger} using only his pinky finger. {challenger} has since taken up knitting as a safer hobby.",
    "{challenger} entered the ring with confidence. Chuck Norris entered with {art}. Confidence lost. {challenger} woke up three days later with a newfound respect for martial arts.",
    "In a display of {art} mastery, Chuck Norris defeated {challenger} so thoroughly that even the referee applauded. {challenger}'s fighting spirit left their body and applied for witness protection.",
    "Chuck Norris used a secret {art} technique on {challenger} that was so powerful, historians will write about it for generations. {challenger} is now a cautionary tale told at dojos worldwide.",
]

CHUCK_QUOTES = [
    "I don't initiate violence, I retaliate with it.",
    "Men are like steel. When they lose their temper, they lose their worth.",
    "I've always found that anything worth achieving will always have obstacles in the way.",
    "A lot of people give up just before they're about to make it. You know you never know when that next obstacle is going to be the last one.",
    "Violence is my last option.",
]


def simulate_battle(challenger: str, martial_art: str) -> BattleResult | str:
    """Simulate a battle. Returns BattleResult or error string if martial art is invalid."""
    chuck_arts = {art.name.lower(): art for art in get_chuck_arts()}

    if martial_art.lower() not in chuck_arts:
        valid = [art.name for art in get_chuck_arts()]
        return (
            f"Invalid martial art: '{martial_art}'. "
            f"You must choose one of Chuck's martial arts: {', '.join(valid)}"
        )

    if not challenger or not challenger.strip():
        challenger = "an unnamed challenger"

    art_name = chuck_arts[martial_art.lower()].name
    outcome = random.choice(VICTORY_TEMPLATES).format(art=art_name, challenger=challenger)
    quote = random.choice(CHUCK_QUOTES)

    return BattleResult(
        winner="Chuck Norris",
        challenger=challenger,
        martial_art_used=art_name,
        outcome=outcome,
        chuck_quote=quote,
    )
