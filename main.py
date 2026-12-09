"""Write the Madam Moiselle DIY perfume recipe entry (revised)."""

import os
from pathlib import Path

ENTRY = (
    "DIY inspired-by, 10ml perfumer alcohol + drops: bergamot12 orange8 "
    "mandarin6 orange-blossom4; Turkish rose10 jasmine6 ylang-ylang4 "
    "mimosa3; patchouli5 white musk4 vanilla3 vetiver2 tonka2 opoponax1. "
    "Macerate dark 14d, shake daily, chill/filter. Patch-test; flammable, "
    "avoid eyes."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280 or ENTRY != ENTRY.strip():
        raise ValueError("entry must be 1-280 trimmed characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
