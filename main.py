#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single one-line patch note for Planet Earth v2.0 to
<output>/entry.txt. Stdlib only, deterministic, no network.
"""

import os
from pathlib import Path

LINE = "Fixed: rain now falls only when the user has forgotten their umbrella at home."


def main() -> None:
    # Self-check against the gate: 1-180 chars, not only whitespace.
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise ValueError("entry line fails the 1-180 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
