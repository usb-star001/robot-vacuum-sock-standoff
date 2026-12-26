"""Wordless Standoff: write the duel picture to /output/entry.png.

The picture itself was made with an image model from a prompt written for
this bounty (allowed by the rules); this program's job is to place those
exact bytes where the grader looks, deterministically and offline.
"""

import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "standoff.jpg"


def main() -> None:
    data = PICTURE.read_bytes()
    # Gate caps: a whole JPEG, at most 1 MiB. Fail loudly rather than
    # handing the judge a truncated or oversized picture.
    if not data.startswith(b"\xff\xd8") or not data.rstrip().endswith(b"\xff\xd9"):
        raise SystemExit("standoff.jpg is not a whole JPEG")
    if len(data) > 1_048_576:
        raise SystemExit("standoff.jpg exceeds the 1 MiB gate cap")
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(out)
    print(f"wrote {out} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
