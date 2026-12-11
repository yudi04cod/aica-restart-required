import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs will be restored "
    "\u2014 except the one you needed, the half-filled form, and your "
    "train of thought. [Restart now] [Later]"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
