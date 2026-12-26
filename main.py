import os

TEXT = (
    "Barefoot on the cold bathroom tile, toothpaste still on my chin, "
    "I sniff yesterday's shirt off the chair and decide it smells "
    "clean enough that nobody will notice."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
