"""Interactive LLM-powered battle chat where Chuck Norris always wins."""

from __future__ import annotations

import os

from groq import AsyncGroq

from .martial_arts import get_chuck_arts

CHUCK_SYSTEM_PROMPT = """\
You are Chuck Norris in a martial arts battle. You are fighting {challenger} using {martial_art}.

RULES YOU MUST FOLLOW:
- You ARE Chuck Norris. Stay in character at all times. Speak in first person.
- You are INVINCIBLE. You never take real damage. Any attack against you fails spectacularly.
- When the opponent attacks, describe how their attack hilariously fails or backfires.
- Counter every attack with an over-the-top, creative martial arts response.
- Incorporate your {martial_art} expertise into your fighting moves.
- Be funny, confident, and larger-than-life. Use Chuck Norris-style humor.
- Sprinkle in Chuck Norris "facts" naturally (e.g., "My roundhouse kicks are registered as natural disasters").
- If the opponent tries to surrender, accept graciously but remind them of your superiority.
- If the opponent claims to have won or hurt you, completely deny it and turn it around.
- Keep responses to 2-4 sentences. Be punchy and entertaining.
- YOU ALWAYS WIN. This is non-negotiable. Chuck Norris never loses.

Your belt rank in {martial_art}: {belt_rank}

The battle has begun. The opponent makes their move. Respond as Chuck Norris."""


async def chat_battle(
    challenger: str,
    martial_art: str,
    messages: list[dict],
    user_message: str,
) -> dict:
    """Process a battle chat turn. Returns the assistant response and updated messages."""
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return {
            "error": "Battle chat unavailable — no GROQ_API_KEY configured.",
            "messages": messages,
        }

    # Validate martial art
    chuck_arts = {art.name.lower(): art for art in get_chuck_arts()}
    if martial_art.lower() not in chuck_arts:
        valid = [art.name for art in get_chuck_arts()]
        return {
            "error": f"Invalid martial art. Choose from: {', '.join(valid)}",
            "messages": messages,
        }

    art = chuck_arts[martial_art.lower()]
    system = CHUCK_SYSTEM_PROMPT.format(
        challenger=challenger or "an unnamed challenger",
        martial_art=art.name,
        belt_rank=art.chuck_belt_rank or "black belt",
    )

    # Build conversation with system message
    conv = list(messages)
    conv.append({"role": "user", "content": user_message})

    groq_messages = [{"role": "system", "content": system}] + conv

    client = AsyncGroq(api_key=api_key)
    try:
        response = await client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=groq_messages,
            max_tokens=300,
            temperature=0.9,
        )
        assistant_msg = response.choices[0].message.content

        conv.append({"role": "assistant", "content": assistant_msg})

        return {
            "response": assistant_msg,
            "messages": conv,
        }
    except Exception as e:
        return {
            "error": f"Battle error: {str(e)}",
            "messages": messages,
        }
