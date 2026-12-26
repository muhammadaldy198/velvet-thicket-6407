"""Write one sentence about a morning lie to /output/entry.txt."""

import os

TEXT = (
    "I tell myself I'll call Dad back when I have real news, then at 7:06 "
    "his voicemail says 'no rush' and I ring him from the kettle with "
    "nothing but toast to report."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
