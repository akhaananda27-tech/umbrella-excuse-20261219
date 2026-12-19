# SPDX-License-Identifier: MIT
import os
from pathlib import Path


def main():
    line = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= 280, f"line must be 1-280 chars, got {len(line)}"
    print(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
