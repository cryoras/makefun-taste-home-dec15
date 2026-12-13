# The ginger-water trick is the one concrete move: whipped in spoon by spoon,
# it makes the filling burst, while the crisp lacy bottoms carry the sizzle.
# Grandma eating the 'broken' ones is the family joke that grows from cooking.
import os

ENTRY = "Grandma's pan-fried pork dumplings: whip cold ginger water into the filling a spoon at a time so they burst under crisp, lacy bottoms; she counted ours, then ate the 'broken' ones herself."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
