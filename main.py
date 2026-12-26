import os
from pathlib import Path

ENTRY = (
    "Please excuse him: I rang at 6:30, he snoozed 4 times and negotiated "
    "like I was his landlord. I let him sleep out of pity; the 9:12 panic "
    "sprint was his solo show. - The Alarm"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
