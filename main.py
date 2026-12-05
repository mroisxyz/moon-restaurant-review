"""Entry for make.fun's "One-Sentence Moon Restaurant Review" bounty.

The program writes a single-sentence Moon restaurant review to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

ENTRY = (
    "Two stars, generously: the terrace is unmatched and the silence impeccable, but "
    "every dish arrives freeze-dried, the wine sublimates before you can toast, and the "
    "bill is the only thing on the Moon with real gravity."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
