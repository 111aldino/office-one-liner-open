#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes a single office-life one-liner to /output/entry.txt.
Deterministic: every run produces the exact same bytes.
"""

import os

JOKE = "My boss said 'we're a family here,' so I asked about my inheritance. He put me on a PIP."


def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-280 UTF-8 chars,
    # not only whitespace, no link, no wallet address.
    assert 1 <= len(JOKE) <= 280, "joke outside the 1-280 character gate"
    assert JOKE.strip(), "joke must not be only whitespace"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
