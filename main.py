import os

LINE = (
    "Potatoes sliced paper-thin, layered with butter and garlic, pressed and "
    "baked till edges shatter like glass: pommes Anna, a $40 side for "
    "pocket change."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
