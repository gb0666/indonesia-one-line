"""Entry for the make.fun bounty 'Indonesia in One Line'.

Writes the chosen one-line promotion of Indonesia to the output file.

Bounty brief: one line of at most 280 characters promoting Indonesia
to the world through its beaches, mountains, food, culture or people,
making someone who has never been there want to book a flight. The
line leans on scale (17,000 islands, 700 languages), a concrete
everyday image (one traffic jam), and the warmth people meet there
(everybody still smiles and says 'santai aja').

Character count: the entry is exactly 128 characters by Python's
len(), inside the 280-character cap; it is a single line, UTF-8
text, and not whitespace-only. The em dash in the line makes it
130 bytes in UTF-8; the gate counts characters, not bytes.

Gate validation (RULES.txt) runs BEFORE writing: UTF-8 text, 1-280
characters, not whitespace-only.
"""
import os

ENTRY = "17,000 islands, 700 languages, one traffic jam that unites them all — and somehow, everybody still smiles and says 'santai aja'."


def main():
    text = ENTRY
    # Gate validation BEFORE writing (lesson from the Printer entry:
    # main.py must prove the entry passes the gate in-session).
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip(), "entry must not be whitespace-only"
    # The gate reads UTF-8 text: prove the entry encodes as UTF-8
    # (it carries an em dash) before writing.
    text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
