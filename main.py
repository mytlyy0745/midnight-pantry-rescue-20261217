"""Write the judged entry text to /output/entry.txt (fallback: ./entry.txt)."""
import os

TEXT = (
    "MIDNIGHT PEANUT-CHILI NOODLES (1 bowl, 10 min)\n"
    "Ingredients: 100 g spaghetti/instant noodles; sauce - 30 g peanut butter, "
    "15 ml soy sauce, 10 ml rice vinegar, 5 g sugar, 5 ml chili oil/crisp, "
    "1 small garlic clove grated; 50 g frozen peas and/or 1 egg.\n"
    "Method:\n"
    "1. Boil noodles in well-salted water 1 min shy of packet time; peas in for "
    "last 2 min. Fry egg meanwhile. Save 120 ml pasta water, then drain.\n"
    "2. Whisk sauce in serving bowl with 60 ml hot pasta water until glossy, "
    "like thin cream.\n"
    "3. Add noodles; toss 30 sec off heat, loosening 1 tbsp pasta water at a "
    "time until strands shine and sauce clings, not pools. Top with egg.\n"
    "Taste/fix: flat = more vinegar; harsh = pinch sugar; dull = extra chili; "
    "salty = splash water + lime.\n"
    "Swaps: tahini/sunflower butter for peanut; any frozen veg; leftover "
    "chicken/tofu warmed in noodle water.\n"
    "Pro tip: sauce in bowl, toss off heat - boiling peanut sauce turns grainy; "
    "starchy water makes it silky. Finish: crushed peanuts/sesame/spring onion."
)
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
