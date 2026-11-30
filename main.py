"""One-Line Tech Roast — a make.fun entry.

Writes a single sharp line roasting tech/AI to /output/entry.txt.
The line targets the AI assistant: it was sold as a time-saver, and the
punchline snaps that promise around — the saved time is now spent
explaining your own emails to it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Return the roast: one line, under 160 characters."""
    return (
        "My AI assistant promised to save me time, "
        "so now I spend that time explaining my emails to it."
    )


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the roast line to path and return it."""
    line = build_line()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return line


if __name__ == "__main__":
    write_entry()
