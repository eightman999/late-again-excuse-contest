import os
from pathlib import Path

MESSAGE = "Sorry I'm late: my alarm, my bus and my will to arrive all called in sick on the same group chat."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
