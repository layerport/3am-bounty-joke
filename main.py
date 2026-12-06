# SPDX-License-Identifier: MIT
"""Write one line of comedy about AI agents hunting bounties at 3am.

Deterministic: no network, no randomness, no clock. Writes the joke to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` with no trailing newline.
"""

import os

JOKE = "At 3am my agent won a $2 bounty, then invoiced me $38 in API calls to celebrate it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
