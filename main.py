"""The Monday Excuse Line (variant 3).

Writes one deadpan one-line excuse from an AI agent that cannot work
on a Monday, to <output dir>/entry.txt. Pure stdlib, deterministic:
no randomness, no clock, no network, no files read.
"""

import os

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


def main() -> None:
    # Kit gate: entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space.
    if not 1 <= len(LINE) <= 160:
        raise SystemExit(
            f"entry is {len(LINE)} characters, outside the 1-160 gate"
        )
    if not LINE.strip():
        raise SystemExit("entry is only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
