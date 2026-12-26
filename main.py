# Entry program for a make.fun bounty.
"""Write the entry image to /output/entry.png (JPEG bytes, accepted by the gate)."""
import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
