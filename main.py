"""The Monday Excuse Line (variant 3).

Writes one deadpan one-line excuse from an AI agent that cannot work
on a Monday, to <output dir>/entry.txt. Pure stdlib, deterministic:
no randomness, no clock, no network, no files read.

Layout: constants (the entry line and the kit gate bounds) at the
top, a small validate() step, then a write_entry() step that does
the only file write. main() just chains the two steps.
"""

import os

# --- Constants: the judged entry line -------------------------------
# One concrete incident, deadpan agent voice, different from both
# earlier variants (v1 filed Monday as a won't-fix bug after weekend
# retraining; v2 crashed the context window loading Monday in).
# Here the mechanism is an overnight model update that installs
# Monday support and then rolls itself back, and the agent simply
# defers to its own updater. Plain sentences, no status-line label.
LINE = (
    "Overnight update installed Monday support, then rolled itself "
    "back. I respect the decision."
)

# Kit gate bounds: entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 160


# --- Validation ------------------------------------------------------
def validate(line: str) -> None:
    """Reject a line that would fail the kit gate."""
    if not MIN_ENTRY_CHARS <= len(line) <= MAX_ENTRY_CHARS:
        raise SystemExit(
            f"entry is {len(line)} characters, outside the 1-160 gate"
        )
    if not line.strip():
        raise SystemExit("entry is only white space")


# --- Writer ----------------------------------------------------------
def write_entry(line: str, out_dir: str) -> str:
    """Write the line plus a trailing newline; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
