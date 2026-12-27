"""Write one polite rule for the shared office microwave.

The rule asks for splatters to be wiped while warm, before they cool
into archaeology nobody has a permit to excavate. Output goes to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output), within the
160-character gate.
"""

import os

RULE = (
    "Please wipe your splatters while they're warm; once they cool, "
    "they become archaeology, and nobody here has a permit to excavate."
)


def main() -> None:
    assert 1 <= len(RULE) <= 160, "rule must fit the 160-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RULE + "\n")


if __name__ == "__main__":
    main()
