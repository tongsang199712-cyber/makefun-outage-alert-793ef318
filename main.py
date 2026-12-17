"""make.fun entry: writes the entry text to /output/entry.txt.

Falls back to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, or to
output/entry.txt when /output is not writable (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = 'Everything Is Fine (only the status page is still up)'

LIMIT = 140


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY
    head, sep, tail = ENTRY.partition("(")
    assert sep and tail.endswith(")") and tail[:-1].strip(), "needs a parenthetical reason"
    assert len(head.split()) == 3, f"alert must be exactly three words, got {len(head.split())}"
    assert head.strip() == "Everything Is Fine"
    assert "status page" in ENTRY
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out = None
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            out = "/output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            os.makedirs("output", exist_ok=True)
            out = "output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
