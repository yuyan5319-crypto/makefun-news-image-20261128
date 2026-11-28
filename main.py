"""news-image-20261128: copy the entry image to the output directory.

The image (entry.png, 1024x1024) sums up the world news of Saturday
28 November 2026 in six panels: the Kunar school blast in Afghanistan,
Russia's record drone-night claim over Ukraine, the US disabling a ship
that breached the Iran blockade in the Gulf of Oman, Taiwan's local
elections under Chinese military pressure, Labor losing Victoria after
12 years in Australia, and the conviction of Kenyan cult leader Paul
Mackenzie over 123 deaths. This program just copies it to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png when set, for
local runs), so both grader runs write identical bytes.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    src = HERE / "entry.png"
    if not src.is_file():
        raise SystemExit("entry.png is missing from the repository")
    # Validate the file really is a PNG before copying it anywhere.
    with open(src, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("entry.png is not a valid PNG file")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write atomically so a partial copy can never be mistaken for output.
    tmp = out_dir / ".entry.png.tmp"
    shutil.copyfile(src, tmp)
    tmp.replace(out_dir / "entry.png")


if __name__ == "__main__":
    main()
