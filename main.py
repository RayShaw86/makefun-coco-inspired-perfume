"""Original inspired-by citrus rose perfume recipe entry."""
import os

ENTRY = (
    "Citrus Rose Veil (original inspired-by blend, not the commercial formula): "
    "into 30 ml perfumer's alcohol add 18 drops bergamot + 12 drops sweet orange; "
    "then 14 drops rose, 8 drops jasmine, 4 drops lychee fragrance oil; finish with "
    "6 drops patchouli, 4 drops vetiver, 5 drops vanilla, 6 drops white musk. "
    "Shake, rest 7 days in a dark cupboard, shake daily, then top up with 2 ml "
    "distilled water and bottle."
)


def main():
    # Final entry: original inspired-by blend, clearly labelled.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
