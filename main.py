import os

ENTRY = "11:47 p.m.: fork-mash tuna, 100g cottage cheese and sriracha in the can—36g protein, 2 minutes, eaten at the open fridge, like it never happened."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
