"""Funniest Error Message for Real Life Wins entry.

Writes one single-sentence error message to /output/entry.txt.
The joke pairs a real HTTP status (410 Gone) with the everyday
mystery of the sock that never comes back from the dryer.
Eleven words, one sentence, punchline in the final count.
"""

from pathlib import Path

ENTRY = "Error 410: Gone; two socks entered the dryer, one sock returned."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
