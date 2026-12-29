"""One-image bounty entry: an innocent cat beside a wrecked sofa.

Copies the entry image into /output as entry.png.
"""

import os
import shutil

SOURCE = "entry.jpg"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
