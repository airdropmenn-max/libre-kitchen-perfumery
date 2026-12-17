import os

ENTRY = """An original kitchen perfume inspired by Libre, one small 20 g bottle: 20% oils, 80% perfumer's alcohol (not vodka).
Top (bright citrus-lavender): lavender 0.60 g, mandarin 0.40 g, petitgrain 0.25 g, blackcurrant 0.15 g.
Heart (soft white floral): orange blossom 0.70 g, lavender 0.50 g, jasmine 0.35 g.
Base (warm skin dry-down): musk 0.45 g, vanilla 0.35 g, cedar 0.15 g, ambergris 0.10 g.
Perfumer's alcohol 16.00 g. Total 20.00 g.
Weigh base + heart oils into a small glass first, rest 10 minutes, stir in the top oils, then add alcohol slowly; cap and swirl.
Macerate 2-3 weeks cool and dark, away from flame, shake gently every few days; chill 2 hours, filter if cloudy, then bottle.
Patch test: dab one drop inside your elbow, wait 24 hours, stop if it itches or reddens."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
