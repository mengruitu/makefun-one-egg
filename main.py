import os
from pathlib import Path


DESCRIPTION = (
    "Sizzle your egg in chili crisp until the edges turn lacy and crackly, "
    "then spoon the hot, crunchy chile oil over the yolk for a fast, "
    "savory breakfast with a kick."
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(DESCRIPTION, encoding="utf-8")


if __name__ == "__main__":
    main()
