import os
from pathlib import Path

MESSAGE = "I'm late because my cat sat on my only clean shirt, looked me in the eye, and fell asleep like a tiny manager denying my leave request."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
