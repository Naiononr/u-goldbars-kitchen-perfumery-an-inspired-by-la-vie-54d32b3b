#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe (make.fun).

Writes ONE text (at most 800 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, voice, a concrete detail, a sharp twist, and
quotable length. Deterministic: fixed strings and fixed arithmetic only.
"""
import os

CANDIDATES = ["La Vie-inspired kitchen perfume (10 g tester). Top: blackcurrant absolute 0.3 g, pear accord 0.5 g. Heart: iris butter 0.4 g, jasmine absolute 0.5 g, orange blossom absolute 0.4 g. Base: praline accord 0.8 g, vanilla absolute 0.7 g, patchouli oil 0.3 g, tonka bean absolute 0.4 g. Perfumer's alcohol 5.7 g (total 10.0 g). 1) Weigh the base into a clean glass vial and swirl. 2) Add the heart, then the top, swirling 30 seconds after each. 3) Add the alcohol, cap, and shake gently. 4) Macerate 14 days in a dark cupboard, shaking daily; rest 48 hours, then decant into a spray vial. Patch test: dab one drop on your inner elbow, wait 24 hours, and do not use it if it irritates.", 'Inspired-by blend, 10 g: blackcurrant 0.3 g, pear 0.5 g, iris 0.4 g, jasmine 0.5 g, orange blossom 0.4 g, praline 0.8 g, vanilla 0.7 g, patchouli 0.3 g, tonka 0.4 g, alcohol 5.7 g. Mix base, heart, top, then alcohol; macerate 14 days dark, shake daily. Patch test on inner elbow for 24 hours first.']

MARKERS = ['blackcurrant', 'pear', 'iris', 'jasmine', 'orange blossom', 'praline', 'vanilla', 'patchouli', 'tonka', '10.0 g', 'Macerate', 'Patch test']
CAP = 800


def score(line):
    low = line.lower()
    s = 0
    if "\n" not in line and 1 <= len(line) <= CAP:
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if "—" in line or ":" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert "\n" not in line and "\r" not in line
    out_dir = os.environ.get("OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars, score", score(line))


if __name__ == "__main__":
    main()
