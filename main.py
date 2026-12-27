# One-line grilled cheese recipe (make.fun revision, round 2).
# Writes the single entry sentence to entry.txt. 195 chars, one sentence.
# Concrete: bread thickness, cheese amount + 2:1 blend, mayo amount outside,
# low heat with temperature, 3 min/side covered, uncover last 30s, rack rest.
from pathlib import Path

LINE = "Spread 1 Tbsp mayo edge-to-edge outside two 1/2-inch sourdough slices, fill 60g grated 2:1 sharp cheddar-Gruyere, cook low, covered, 3 min/side at 150C/300F, uncover last 30s, rest 1 min on rack."


def main() -> None:
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
            return
        except OSError:
            continue
    raise RuntimeError("entry.txt could not be written")


if __name__ == "__main__":
    main()
