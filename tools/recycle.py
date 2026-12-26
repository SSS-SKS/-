# SPDX-License-Identifier: MIT
"""Battery recycling scenarios. All rates are fractions, not percentages."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, localcontext
import json
from pathlib import Path
import sys


def number(value, name, *, rate=False, signed=False):
    try:
        x = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"{name}: expected a decimal number") from exc
    if not x.is_finite() or (not signed and x < 0) or (rate and x > 1):
        raise ValueError(f"{name}: expected " + ("0 to 1" if rate else "a finite value in range"))
    if x and not -30 <= x.adjusted() <= 30:
        raise ValueError(f"{name}: magnitude outside supported range")
    return x


def scenario(c="0.8", gamma="0.95", r="0.85", electricity="0.6",
             factor="0.5", other="0.14", target="0.7"):
    """Return a mass fraction and t CO2 per tonne processed, on separate bases."""
    with localcontext() as ctx:
        ctx.prec = 36
        c, gamma, r, goal = [number(v, key, rate=True) for key, v in
                             zip(("c", "gamma", "r", "target"), (c, gamma, r, target))]
        power = number(electricity, "electricity") * number(factor, "factor")
        net = power + number(other, "other", signed=True)
        ceiling = gamma * r
        minimum = None if goal > ceiling else (goal / ceiling if goal else Decimal(0))
        return dict(recovery=float(c * ceiling), intensity=float(net),
                    max_recovery_at_full_collection=float(ceiling),
                    minimum_collection_for_target=None if minimum is None else float(minimum))


def batch(path):
    """Validate the entire CSV before writing any results."""
    keys = ("c", "gamma", "r", "electricity", "factor", "other", "target")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != list(keys):
            raise ValueError("expected header: " + ",".join(keys))
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"line {reader.line_num}: wrong column count")
            try:
                rows.append({**row, **scenario(**row)})
            except ValueError as exc:
                raise ValueError(f"line {reader.line_num}: {exc}") from exc
        if not rows:
            raise ValueError("no scenarios")
    writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="batch input instead of individual parameters")
    for key, help_text in dict(c="collection fraction", gamma="fraction reaching the effective process",
                               r="element recovery in that process", electricity="MWh/t processed",
                               factor="t CO2/MWh", other="other net t CO2/t processed",
                               target="desired chain recovery fraction").items():
        parser.add_argument("--" + key, help=help_text)
    args = vars(parser.parse_args())
    path = args.pop("csv")
    params = {k: v for k, v in args.items() if v is not None}
    try:
        if path is not None:
            if params:
                parser.error("use either --csv or individual parameters")
            batch(path)
        else:
            print(json.dumps(scenario(**params), indent=2, allow_nan=False))
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
