# Submission builder: perfect iced matcha latte, weighed in grams.
# Slug u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.
# Method notes: sift, paste first, M-whisk, spoon-layer over milk.
import os

LINES = [
    "Perfect Iced Matcha Latte (1 glass)",
    "4 g ceremonial matcha, 60 g water at 75C, 12 g honey or sugar syrup, 150 g cold whole milk (or oat milk), 80 g ice.",
    "1) Sift matcha into a bowl; add 15 g of the water and whisk to a smooth paste.",
    "2) Add the rest of the water; whisk fast in an M shape 20-30 seconds until frothy.",
    "3) Stir sweetener into the milk, pour over ice in a tall glass.",
    "4) Pour matcha slowly over the back of a spoon so it layers green on white; stir before drinking.",
    "Tip: keep the ratio near 1 g matcha to 15 g water and never use boiling water - 75C keeps it sweet and vivid, boiling makes it bitter and dull.",
]
ENTRY = "\n".join(LINES)
LIMIT = 1000
DEST = "/output/entry.txt"
REQUIRED = ("4 g ceremonial matcha", "60 g water", "150 g cold", "whisk", "layers", "75C")


def gate(text):
    """Confirm grams, whisking, layering and the temperature tip survive."""
    if text != text.strip() or not text:
        raise ValueError("blank or padded entry")
    if len(text) > LIMIT:
        raise ValueError(f"over limit: {len(text)}")
    missing = [token for token in REQUIRED if token not in text]
    if missing:
        raise ValueError(f"missing details: {missing}")
    text.encode("utf-8")  # plain encodable text only
    return text


def emit():
    final = gate(ENTRY)
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as fh:
        fh.write(final + "\n")
    print(f"matcha recipe ready ({len(final)}/{LIMIT} chars)")


if __name__ == "__main__":
    emit()
