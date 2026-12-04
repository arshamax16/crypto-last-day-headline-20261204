"""The Headline From Crypto's Last Day.

Writes a single newspaper headline to /output/entry.txt.
Stdlib only. No assets, no network, no absolute system paths.
"""

import os


HEADLINE = "CRYPTO, 17, DIES PEACEFULLY; IN LIEU OF FLOWERS, FAMILY REQUESTS FIAT"


def main():
    if not (1 <= len(HEADLINE) <= 200):
        raise ValueError("headline must be 1-200 characters")
    if "\n" in HEADLINE or "\r" in HEADLINE:
        raise ValueError("headline must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            for sub in os.listdir(path):
                sub_path = os.path.join(path, sub)
                if os.path.isfile(sub_path):
                    os.remove(sub_path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
