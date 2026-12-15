import os
from pathlib import Path

ENTRY = (
    "3am and you ate shredded cheese by the handful "
    "like a raccoon with a mortgage. I saw everything."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
