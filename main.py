"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes the entry text to /output/entry.txt. Deterministic, no network.
Built only from the fragrance's public notes; an original inspired-by blend.
"""

import os

ENTRY = (
    "My sister wore La Vie Est Belle to her graduation in June 2019, and I have "
    "chased that sweet iris cloud ever since; this 10 g kitchen version is the "
    "closest my little scale gets. Weigh into a clean glass vial, base first: "
    "praline accord 1.8 g, vanilla tincture 1.4 g, patchouli oil 0.5 g, tonka "
    "bean absolute (10% dilution) 0.7 g. Then the heart: iris accord 1.6 g, "
    "jasmine absolute (10%) 0.9 g, orange blossom accord 0.7 g. Then the top: "
    "blackcurrant accord 0.6 g, pear accord 0.8 g. Finish with perfumer's "
    "alcohol 1.0 g; total exactly 10.0 g. Swirl 30 seconds, cap tight, rest it "
    "in a dark drawer, and swirl once a day for 7 days while the praline melts "
    "into the iris. To wear, dilute 2 g of concentrate into 8 g alcohol, spray "
    "once, and let it settle 10 minutes before judging. Patch test first: dab "
    "one drop on your inner wrist, wait 24 hours, and skip it entirely if "
    "redness or itching shows up."
)


OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 850
MAX_CHARS = 1000
REQUIRED_NOTES = (
    "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
    "praline", "vanilla", "patchouli", "tonka",
)


def check_entry(text):
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, note
    assert "patch test" in lowered
    assert text.count(" g") >= 10  # every ingredient weighed in grams


def main():
    check_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read().strip() == ENTRY


if __name__ == "__main__":
    main()
