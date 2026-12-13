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


def check_gate(line: str) -> bytes:
    """Return the exact bytes to write, after checking the kit gate.

    The gate counts characters, not bytes: the em dash is one character
    but three UTF-8 bytes, so the two lengths differ and both matter
    (characters for validity, bytes for the size tie-break).
    """
    assert 1 <= len(line) <= 120, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.strip() == line and line.strip()
    return line.encode("utf-8")


def main() -> None:
    data = check_gate(LINE)

    os.makedirs("/output", exist_ok=True)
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
