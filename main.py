"""Write one umbrella excuse, capped at 280 characters."""

import os

LINE = (
    "Sorry, I didn't vanish — I entered witness protection after you left "
    "me in two taxis, lent me to your cousin in 2019, and opened me into "
    "a gale until my ribs clicked like castanets; I now answer only "
    "to 'Steve' under a café awning."
)

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
