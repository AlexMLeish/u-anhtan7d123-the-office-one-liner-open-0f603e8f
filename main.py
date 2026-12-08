"""The Office One-Liner Open — entry program.

Writes one joke about office life to /output/entry.txt.

The joke mines the all-staff reply-all storm: trying to leave the mailing
list gets the narrator promoted to running it. One situation, one twist,
first-person, no stock meeting lines.
"""

import os

JOKE = (
    "I replied 'please remove me from this list' to the all-staff email. "
    "Forty people replied too \u2014 twelve asking the same, and one from IT "
    "adding me to the admin group."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE.encode('utf-8'))} bytes to {path}")


if __name__ == "__main__":
    main()
