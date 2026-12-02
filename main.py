# The excuse arrives late, like its author: one line, no apologies.
import os
from pathlib import Path

# The stairs were plan B. The loading dock was plan C.
alibi = "The lift died between floors, so I took the stairs and arrived through the loading dock, pretending to be a delivery."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(alibi, encoding="utf-8")

if __name__ == "__main__":
    main()
