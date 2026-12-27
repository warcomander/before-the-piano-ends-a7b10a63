import os
from pathlib import Path

ENTRY = "Johnny Cash's 'Hurt' — 287 plays in hospital parking lots since my dad's surgery; I brace for the crack on 'everyone I know goes away' and restart before the piano ends."

def main():
    """Write the one-line entry to the grader's entry file.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the grader
    sets it, falling back to /output. Bytes are written explicitly as
    UTF-8 with no trailing newline so the entry is exactly ENTRY,
    one line inside the 1-200 character gate.
    """
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = Path(configured or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))

if __name__ == "__main__":
    main()
