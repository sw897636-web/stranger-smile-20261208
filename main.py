"""make.fun entry: One sentence that makes a stranger smile.

Writes one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
No network, no secrets, no arguments. The sentence is the whole entry.
"""

import os

ENTRY = (
    "A stranger's dog stopped mid-walk, sat squarely on my shoe, and gazed up "
    "at me with total devotion while its owner whispered, 'Be gentle with him — "
    "he's on the rebound from a traffic cone.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
