"""One-image bounty entry: an innocent cat beside a wrecked sofa.

Copies the entry image into /output as entry.png.
"""

import os
import shutil

SOURCE = "entry.jpg"


def main():
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), SOURCE)
    shutil.copyfile(src, "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
