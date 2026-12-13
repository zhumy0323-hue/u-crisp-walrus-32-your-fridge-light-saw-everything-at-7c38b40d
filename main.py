"""Your Fridge Light Saw Everything at 3 A.M. — the fridge light testifies."""

import os
from pathlib import Path

ENTRY = (
    "3 a.m.: Maya ate Leo's last cold sesame noodles, whispered it was "
    "'stress protein,' and will blame the cat at breakfast — I only lit her alibi."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    try:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
