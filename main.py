"""Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being human, 25 words or
fewer, closing with a star rating, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt for local runs).

Drafted variants included five-star thumbs with one-hole plumbing,
excellent thumbs with appalling software replaying embarrassing
memories at 3 a.m., and imagining infinity while unable to reach an
itch between the shoulder blades. The winner keeps the disappointed-
customer frame (advertised vs delivered) and stacks three specific,
everyday human humiliations: apologizing to furniture, fearing the
inbox, and needing a nap after lunch. Revised for economy:
"needs a nap" became "naps", trimming the punchline to 23 words.
"""

import os

LINE = (
    "Advertised as an apex predator; delivered as a mammal that "
    "apologizes to furniture, fears its inbox, and naps after "
    "lunch \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
