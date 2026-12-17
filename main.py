"""Write the judged entry text to /output/entry.txt (fallback: ./entry.txt)."""
import os

TEXT = 'MIDNIGHT PEANUT-CHILI NOODLES (1 bowl, 10 min)\nIngredients: 100 g spaghetti or instant noodles; sauce — 30 g peanut butter, 15 ml soy sauce, 10 ml rice vinegar, 5 g sugar, 5 ml chili oil/crisp, 1 small garlic clove grated; 50 g frozen peas or 1 egg (optional).\nMethod:\n1. Boil noodles in well-salted water 1 minute shy of packet time; add peas for the last 2 minutes. Save 120 ml hot pasta water before draining.\n2. While they cook, whisk sauce in your serving bowl with 60 ml pasta water until glossy and pourable, like thin cream.\n3. Add drained noodles straight in; toss 30 seconds off the heat, loosening with pasta water 1 tbsp at a time until every strand shines. Top with a fried egg if using.\nPro tip: build the sauce in the bowl first and toss off the heat — boiling peanut sauce makes it seize and turn grainy; starchy water is what makes it cling.'
CAP = 1000


def main():
    out = TEXT + "\n"
    assert len(out) <= CAP, f"entry is {len(out)} chars, cap is {CAP}"
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(out)
    print(TEXT)
    print(f"({len(out)} chars incl. newline, cap {CAP}, written to {path})")


if __name__ == "__main__":
    main()
