#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes one roast line to /output/entry.txt. The gate requires UTF-8 text
of 1 to 180 characters; this line is 101. Print-only: no file reads,
no other writes, no network, no arguments.
"""

LINE = "My router treats every video call like a haunted house: fine until I speak, then it screams and dies."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
