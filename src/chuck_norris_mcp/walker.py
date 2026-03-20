from __future__ import annotations

import json
import random
from pathlib import Path

from .models import WalkerEpisode

_DATA_DIR = Path(__file__).parent / "data"

_episodes: list[dict] | None = None

WALKER_QUOTES = [
    "A ranger never gives up. A ranger never gives in.",
    "Justice isn't something you wait for. It's something you fight for.",
    "When you side with the law, you don't need a gun. You just need the truth — and a roundhouse kick.",
    "I don't believe in luck. I believe in hard work, determination, and the occasional well-placed kick.",
    "The badge doesn't make the man. The man makes the badge.",
    "In Texas, we don't call 911. We call Walker.",
    "Evil doesn't take a day off, and neither do I.",
    "A man's word is his bond. Break it, and you'll answer to me.",
    "I walk softly, but I carry a big roundhouse kick.",
    "Some people pray for justice. I deliver it.",
    "There are two things in life you can count on: Texas sunsets and Texas Rangers.",
    "The only thing stronger than my kick is my sense of justice.",
]

SPEECH_TEMPLATES = [
    "Let me tell you something about {topic}. In this great state of Texas, we believe that {topic} is something worth fighting for. And when I say fighting, I mean standing up for what's right — with your fists if necessary, but always with your heart first. A ranger knows that {topic} isn't just a word — it's a way of life. And anyone who stands against it will have to answer to this badge... and this boot.",
    "Now, I've seen a lot of things in my years as a Texas Ranger. I've faced down outlaws, drug lords, and worse. But {topic}? That's something that hits close to home. You see, {topic} is the backbone of everything we stand for. Without it, we're just tumbleweeds in the wind. So I say we plant our boots firmly on the ground and defend {topic} with everything we've got.",
    "You know what separates the good guys from the bad guys? It's not the badge, and it's not the gun. It's {topic}. Every ranger worth their salt knows that {topic} is what keeps this world from falling apart. And as long as I'm wearing this star on my chest, I'll make sure {topic} is protected — one roundhouse kick at a time.",
    "People ask me, 'Walker, why do you care so much about {topic}?' And I tell them: because someone has to. {topic} doesn't defend itself. It needs champions — people willing to stand in the gap, take the hits, and keep moving forward. That's what a ranger does. That's what I do. And I'll keep doing it until my last roundhouse kick.",
]


def _load_episodes() -> list[dict]:
    global _episodes
    if _episodes is None:
        with open(_DATA_DIR / "walker_episodes.json", encoding="utf-8") as f:
            _episodes = json.load(f)
    return _episodes


def get_episode(
    season: int | None = None,
    episode: int | None = None,
) -> WalkerEpisode | str:
    episodes = _load_episodes()

    if season is not None and episode is not None:
        for ep in episodes:
            if ep["season"] == season and ep["episode"] == episode:
                return WalkerEpisode(**ep)
        return f"Episode S{season:02d}E{episode:02d} not found in the database."

    if season is not None:
        season_eps = [ep for ep in episodes if ep["season"] == season]
        if not season_eps:
            return f"No episodes found for season {season}."
        ep = random.choice(season_eps)
        return WalkerEpisode(**ep)

    ep = random.choice(episodes)
    return WalkerEpisode(**ep)


def get_quote() -> str:
    return random.choice(WALKER_QUOTES)


def generate_speech(topic: str) -> str:
    template = random.choice(SPEECH_TEMPLATES)
    return template.format(topic=topic)
