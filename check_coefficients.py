"""Every Buono with a redemption coefficient: its rates must give it back.

The coefficient in the foglio informativo is exact; the period rates are
published rounded to two decimals, so they reproduce it only within a few
parts in ten thousand. A typo in a rate or in the coefficient, or a rate
read wrong by a bot, shows up far beyond that. The app runs the same check.
"""

import json
import sys

TOLERANCE = 3e-4


def montante(product: dict) -> float:
    steps = product["rates"]["steps"]
    duration = product["dates"]["months"]
    total = 1.0
    for i, step in enumerate(steps):
        until = steps[i + 1]["months"] if i + 1 < len(steps) else duration
        total *= (1 + float(step["rate"])) ** ((until - step["months"]) / 12)
    return total


def main(path: str = "catalogo.json") -> int:
    products = json.load(open(path, encoding="utf-8"))["products"]
    errors = []
    checked = 0
    for p in products:
        if "maturityFactor" not in p:
            continue
        if p["method"] != "COMPOUND" or p["rates"]["type"] != "FROM_START" or "months" not in p["dates"]:
            errors.append(f"{p['id']}: maturityFactor on a product that is not a Buono")
            continue
        official = float(p["maturityFactor"])
        computed = montante(p)
        checked += 1
        if abs(computed - official) / official >= TOLERANCE:
            errors.append(f"{p['id']}: the rates give {computed:.8f}, the coefficient is {official}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"{checked} coefficients agree with their rates")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
