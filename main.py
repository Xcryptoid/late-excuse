import os

LINE = "I got stuck behind a goose that had learned to read the crosswalk signals and held me at the kerb until the light changed twice."

# Self-check: the judge's second criterion is the size of the absurd leap,
# and its third is a twist at the end that pays off the excuse. Refuse to
# ship a line that lost either half of it: the goose must still be the
# cause, and the light changing twice must still be the payoff.
if "goose" not in LINE:
    raise SystemExit("entry lost its absurd cause")
if "light changed twice" not in LINE:
    raise SystemExit("entry lost its twist")
if LINE.count(".") != 1 or not LINE.endswith("."):
    raise SystemExit("entry is not one sentence")

if not 1 <= len(LINE) <= 199 or not LINE.strip():
    raise SystemExit("entry out of gate")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
