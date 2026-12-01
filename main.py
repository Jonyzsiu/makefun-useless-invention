#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes a single one-line pitch (183 characters) for a completely useless
everyday invention to /output/entry.txt. Deterministic: the same text is
written on every run, with no input, no randomness and no network.
"""

import os

PITCH = (
    "Investors, meet the ToastSaver: a toaster that saves your toast "
    "by never toasting it. Bread stays raw, mornings stay calm, and "
    "for $299 your kitchen remains a place of pure potential."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

MAX_PITCH_LENGTH = 200


def validate_pitch(pitch: str) -> None:
    """Guard the pitch before writing: non-empty, one line, within limit."""
    assert pitch, "pitch must not be empty"
    assert len(pitch) <= MAX_PITCH_LENGTH, (
        f"pitch is {len(pitch)} chars, over the {MAX_PITCH_LENGTH} limit"
    )
    assert "\n" not in pitch, "pitch must be a single line"
    assert pitch.endswith("."), "pitch must end with a period"
    assert "ToastSaver" in pitch, "pitch must name the invention"


def main() -> None:
    validate_pitch(PITCH)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
