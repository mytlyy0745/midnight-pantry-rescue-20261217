"""Write the judged entry text to /output/entry.txt (fallback: ./entry.txt)."""
import os

TEXT = 'MIDNIGHT PEANUT-CHILI NOODLES (1 bowl, 10 min)\nIngredients: 100 g spaghetti or instant noodles; sauce — 30 g peanut butter, 15 ml soy sauce, 10 ml rice vinegar, 5 g sugar, 5 ml chili oil/crisp, 1 small garlic clove grated; 50 g frozen peas or 1 egg (optional).\nMethod:\n1. Boil noodles in well-salted water 1 minute shy of packet time; add peas for last 2 minutes. Fry the egg meanwhile, if using. Save 120 ml pasta water before draining.\n2. Meanwhile whisk sauce in serving bowl with 60 ml pasta water until glossy, like thin cream.\n3. Add drained noodles; toss 30 seconds off heat, loosening with pasta water 1 tbsp at a time until strands shine. Top with egg.\nTaste/fix: flat = more vinegar; harsh = pinch sugar; sleepy = extra chili. Crushed peanuts/sesame if cupboard offers.\nPro tip: sauce in bowl first, toss off heat — boiling peanut sauce seizes grainy; starchy water makes it cling.'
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
