#!/usr/bin/env python3
"""One-line ramen recipe entry: writes the single line to /output/entry.txt."""

import os

LINE = (
    "Simmer chicken stock with ginger and charred onion 20min, whisk "
    "soy-mirin tare, egg yolk and mayo in the bowl for cream, pour broth "
    "over ramen cooked 2min, top with jammy egg, scallions, chili oil."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
