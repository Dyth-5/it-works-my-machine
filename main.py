import os

TEXT = (
    "It works on my machine — because mine still has the undocumented "
    ".env from March, the warm cache from March, and no CEO watching at 3 a.m. "
    "like during your demo."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
