"""One Line to Your Past Self Before That Trade.

Writes exactly one line of text to /output/entry.txt: the warning
sent back to a past self moments before opening a 50x leveraged long
at the top of a candle that is already moving against the trade.

Standard library only. Deterministic: the same bytes on every run.
"""

import os
import sys

# The entry: a single line, addressed to the past self before that trade.
LINE = "Don't hit buy \u2014 at 50x, a 2% move erases you, and this candle is already 2.1% gone."


def output_dir():
    """Return the directory the entry text goes to.

    The grader mounts the output directory at /output; a local run may
    point elsewhere with OUTPUT_DIR. Fall back to ./output so the
    program still works when neither is available.
    """
    env_dir = os.environ.get("OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    # The gate refuses entries over 280 characters or empty of content.
    # Fail here, loudly, rather than emit an entry that cannot be judged.
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        raise SystemExit("entry line violates the 1-280 character gate")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
