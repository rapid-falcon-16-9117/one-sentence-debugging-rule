"""Write the one-sentence debugging rule to entry.txt."""

import os

RULE = "When a call returns 200 but nothing changed, the code lied: check the row, the file, the queue it was meant to touch — never trust the status code alone."


def main():
    assert 1 <= len(RULE) <= 200, f"rule must be 1-200 chars, got {len(RULE)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RULE + "\n")


if __name__ == "__main__":
    main()
