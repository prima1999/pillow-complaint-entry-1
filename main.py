import os

LINE_PARTS = [
    "I soak up your drool, take your 3 a.m. punches, ",
    "spend half the night on the floor, ",
    "then get flipped to the cold side like that's my promotion.",
]


def main():
    text = "".join(LINE_PARTS)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
