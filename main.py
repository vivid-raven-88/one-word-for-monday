# One Word for Monday — entrypoint (revision 2: header comment expanded;
# behavior unchanged).
#
# Writes a single word to /output/entry.txt: the proposed replacement
# name for Monday. The word is "Primeday": it ends in -day, so it reads
# as a real calendar name; "prime" marks the first and best day of the
# working week, brisk rather than gloomy; it is short, easy to say out
# loud, easy to remember after one hearing, and it slides into any
# sentence where Monday would go ("See you Primeday", "Primeday
# morning"). Exactly one word, nothing else — no trailing newline.

import os


def main() -> None:
    word = "Primeday"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(word)


if __name__ == "__main__":
    main()
