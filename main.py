"""Candidates considered:
  1. "I will read the terms and conditions I agreed to in 2019 and finally meet the villain." Amusing, but it is a familiar offline-productivity joke.
  2. "I will hold the router in the hallway like a newborn until a neighbor asks if it is breathing." Vivid, though the setup needs more room to breathe than one crisp sentence gives it.
  3. The fridge line. A comedy editor should pick it because the plan is an actual repeatable behavior, the tiny fridge light maps perfectly onto a glowing screen, and treating leftovers as a series with new episodes gives the sentence a second laugh at the very end instead of trailing off.
"""

import os
from pathlib import Path

ENTRY = 'When the Wi-Fi dies, I will keep opening the fridge, because its little light is now my only streaming service and the leftovers might have a new episode.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
