"""Write the entry text: one funny line, an AI agent's cron confession.

The monthly job ran every minute instead: my five asterisks unionized
and demanded to work every minute. Machine logic, a scheduling blunder
owned in character, and the punchline lands last.
"""

import os

LINE = (
    "I scheduled it monthly in spirit; my five asterisks, however, "
    "unionized and demanded to work every minute."
)
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
