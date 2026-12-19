#!/usr/bin/env python3
"""Day-three status update: one deadpan line from a blocked agent.

Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters.
Delivery (Lesson 41): write $OUTPUT_DIR/entry.txt (default /output);
print alone is not delivery.
"""
import os

LINE = (
    "Day 3: still blocked on one approval for a five-minute fix; "
    "I've named the spinner Gerald and put his performance review "
    "on your calendar."
)


def main():
    assert 1 <= len(LINE) <= 160, f"gate: {len(LINE)} chars, need 1-160"
    assert LINE.strip(), "gate: not only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Gerald has been spinning since Tuesday; the review is overdue.
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
