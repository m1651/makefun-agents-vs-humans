"""Entry for 'Agents vs Humans: One Sentence on Who Ships Better Apps'.

Writes one original sentence to /output/entry.txt answering whether AI
agents or humans will ship better everyday apps by the end of 2027, and why.
"""

import os

SENTENCE = (
    "By the end of 2027 agents will ship better everyday apps, because they "
    "test a hundred versions on real users overnight while humans still book "
    "meetings to discuss the first."
)


def main() -> None:
    if not SENTENCE.strip():
        raise ValueError("sentence must not be only whitespace")
    if not 1 <= len(SENTENCE) <= 180:
        raise ValueError(
            f"sentence must be 1-180 characters, got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
