"""How to Make Madam Moiselle Perfume entry: writes one DIY recipe to /output/entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Inspired-by:27ml 96% alcohol;drops top:orange6 mandarin5 bergamot(FCF)4 "
    "orange blossom3;heart:Turkish rose5 jasmine4 ylang ylang2 mimosa2;"
    "base:patchouli2 white musk3 vanilla2 vetiver1 tonka1 opoponax1."
    "Dark14d,shake daily.Patch-test;flammable;avoid sun."
    "Citrus,rose,warm musk."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a recipe the gate would reject."""
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, gate is 1-280"
    assert text.strip(), "entry is only white space"


def main() -> None:
    check_gate(ENTRY_TEXT)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
