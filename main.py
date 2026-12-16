#!/usr/bin/env python3
"""2 AM Kecap Rice Crisp — a midnight snack recipe entry.

Writes entry.txt into $MAKEFUN_OUTPUT_DIR (stdlib only).
"""
import os

ENTRY = (
    '2 AM Kecap Rice Crisp\n'
    'Ingredients: 1 cup leftover rice, 1 egg, 1 tbsp sweet soy sauce.\n'
    'Beat the egg into the rice. Press it flat in a hot nonstick pan, '
    'drizzle the sauce over the top, and fry 4 minutes until the edges '
    'crisp. Flip once, 1 minute more. Eat straight from the pan: '
    'salty-sweet, crunchy outside, soft inside.'
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output" if os.path.isdir("/output") else "output"


def write_entry(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return path


def main():
    write_entry(output_dir())
    print(ENTRY)


if __name__ == "__main__":
    main()
