import os

ENTRY = "Whisk the seasoning packet into a raw egg yolk with a splash of hot noodle water, then toss for a glossy, silky sauce that clings like carbonara."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
