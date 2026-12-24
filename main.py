"""One Word for Your Wi-Fi Speed Right Now.

One word plus a note of at most eight words, inside 180 characters,
written to entry.txt. The word is Glacial; the GIF has buffered since 1998.
"""
import os

# Revised after a local run: the note stays at six words, inside the eight-word cap.

TEXT = "Glacial - a three-second GIF, buffering since 1998."


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 180, len(TEXT)
    assert len(TEXT.split(" - ", 1)[1].split()) <= 8
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
