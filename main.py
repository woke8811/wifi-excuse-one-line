"""Router-gremlin confession booth, one apologetic line only.

No packet sniffing here: a tiny namedtuple holds the excuse,
a bouncer verifies its shape, and the booth stamps the ticket.
"""

import os
from collections import namedtuple
from pathlib import Path

GremlinConfession = namedtuple(
    "GremlinConfession", ["excuse_text", "char_budget", "souvenir_words"]
)

CONFESSION = GremlinConfession(
    excuse_text=(
        "I didn't drop you; I briefly died of embarrassment after carrying "
        "47 devices, your neighbor's microwave, and three walls that clearly hate me."
    ),
    char_budget=200,
    souvenir_words=("devices", "microwave", "walls"),
)


def bouncer_at_the_booth(confession):
    text = confession.excuse_text
    if text.strip() != text or "\n" in text or "\r" in text:
        raise ValueError("gremlin excuse must be one tidy line")
    if len(text) > confession.char_budget:
        raise ValueError("gremlin excuse outgrew the booth")
    if not text.endswith("."):
        raise ValueError("gremlin excuse needs its final full stop")
    missing = [w for w in confession.souvenir_words if w not in text]
    if missing:
        raise ValueError(f"gremlin forgot souvenirs: {missing}")
    return text


def stamp_the_ticket(text):
    ticket_window = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    ticket_window.parent.mkdir(parents=True, exist_ok=True)
    ticket_window.write_text(text + "\n", encoding="utf-8")


def open_the_booth():
    approved = bouncer_at_the_booth(CONFESSION)
    stamp_the_ticket(approved)
    print(approved)
    return approved


if __name__ == "__main__":
    open_the_booth()
