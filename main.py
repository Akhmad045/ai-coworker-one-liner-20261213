"""AI Coworker One-Liner Sprint.

Writes the one-liner to /output/entry.txt. The line sets up concrete office
deliverables, lets "the human touch" promise something warm, then reveals
the human contribution is only the byline on the cover.
"""

import os

LINE = (
    "My AI coworker did the report and slides, then asked me to add "
    "the human touch — my name on the cover."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE

    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)

    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == data, (written, data)
    # Round-trip: the gate reads UTF-8 text, so the bytes must decode back
    # to exactly the one line, with no trailing newline sneaking in.
    assert written.decode("utf-8") == LINE
    assert not written.endswith(b"\n")
    print(f"wrote {len(data)} bytes, {len(LINE)} chars")


if __name__ == "__main__":
    main()
