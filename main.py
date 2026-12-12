"""Loading Screen Tip for Real Life — make.fun entry.

Writes one loading-screen tip to entry.txt in the output directory.
"""

import os
from pathlib import Path

# One line, loading-screen style: a real-life tip nobody asked for.
ENTRY = (
    "TIP: Pressing the elevator button again won't make it arrive faster "
    "— but it does unlock the achievement 'Hope, Level 12'."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
