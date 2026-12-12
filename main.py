"""Write a one-line instant-noodles Yelp review joke.

The five-star rating sets up the review, while 400 purchases establish the
customer's loyalty. He has ignored the three-minute instruction so often that
the noodles speak as a deadline, with the crunchy-at-2-a.m. image as the payoff.
"""

import os
from pathlib import Path

ENTRY = "5 stars for loyalty: he has bought me 400 times and never once read my instructions. Three minutes, sir. I am not a suggestion. I am a deadline you keep eating crunchy at 2 a.m."


def main():
    assert 1 <= len(ENTRY) <= 199
    content = ENTRY.encode("utf-8")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(content)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
