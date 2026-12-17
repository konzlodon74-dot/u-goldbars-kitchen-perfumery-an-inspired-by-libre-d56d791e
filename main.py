import os
from pathlib import Path

TEXT = """Libre-Inspired Perfume (30 ml)
Original kitchen-table interpretation, beginner friendly.

Ingredients:
Top: lavender oil 0.6 g, mandarin oil 0.5 g, blackcurrant bud absolute 0.2 g, petitgrain oil 0.4 g
Heart: lavender absolute 0.5 g, orange blossom absolute 0.6 g, jasmine absolute 0.4 g
Base: white musk accord 0.8 g, vanilla absolute 0.5 g, cedarwood oil 0.4 g, ambergris accord substitute 0.3 g
Perfumer's alcohol 24.8 g

Mix:
1. Put base, heart, then top in a clean glass bottle.
2. Add alcohol, swirl until dissolved.
3. Seal, macerate dark and cool 14 days, swirl daily.
4. Rest 2 days, funnel into a spray bottle.

Safety: patch test inner elbow 24 hours; stop if irritation. Avoid eyes and flames.
"""


def main():
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
