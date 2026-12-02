"""Name the Final Boss — entry generator.

Writes the final boss name to entry.txt inside the output directory
given by MAKEFUN_OUTPUT_DIR (fallback: /output).
"""

import os

# The boss name is exactly three words, fifteen characters in total.
FINAL_BOSS_NAME = "The Last Hunger"
BOSS_NAME = FINAL_BOSS_NAME
OUTPUT_FILENAME = "entry.txt"


def is_valid_name(name):
    """Gate-check: 1-60 chars, 1-3 words, single line, no blank,
    no leading/trailing whitespace."""
    if not name:
        return False
    if name != name.strip():
        return False
    if len(name) < 1 or len(name) > 60:
        return False
    if "\n" in name or "\r" in name:
        return False
    words = name.split(" ")
    if len(words) < 1 or len(words) > 3:
        return False
    return True


def main():
    if not is_valid_name(BOSS_NAME):
        raise ValueError("Boss name failed gate-check")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
