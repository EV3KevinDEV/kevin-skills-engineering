"""Compare a purchase BOM with an optional in-house production plan, offline."""

import argparse
import csv
import json
import re
import sys
from contextlib import nullcontext
from decimal import Decimal, ROUND_HALF_UP, localcontext
from pathlib import Path


HEADER = "item,currency,per_unit,spares,pack,moq,pack_price".split(",")


def number(value, name, *, count=False, positive=False, unknown=False):
    """Bound the inputs so products, sums and cap checks retain full precision."""
    if unknown and value in ("", "?"):
        return None
    pattern = r"[0-9]{1,12}" if count else r"[0-9]{1,12}(?:\.[0-9]{1,12})?"
    if not re.fullmatch(pattern, value):
        kind = "integer" if count else "decimal"
        raise ValueError(f"{name} requires a nonnegative {kind} (up to 12 digits per part)")
    result = int(value) if count else Decimal(value)
    if positive and not result:
        raise ValueError(f"{name} must be positive")
    return result


def ceil_div(n, d):
    return (n + d - 1) // d


def buy_lines(stream, qty, currency):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("expected CSV header " + ",".join(HEADER))
    seen = set()
    for row in reader:
        prefix = f"CSV line {reader.line_num}"
        if len(row) != len(HEADER):
            raise ValueError(f"{prefix} requires {len(HEADER)} fields")
        item, code, per, spares, pack, moq, price = (cell.strip() for cell in row)
        if not item or item in seen:
            raise ValueError(f"{prefix} requires a unique nonempty item")
        seen.add(item)
        if code != currency:
            raise ValueError(f"{prefix} currency must be {currency}")
        per = number(per, f"{prefix} per_unit", count=True, positive=True)
        spares = number(spares, f"{prefix} spares", count=True)
        pack = number(pack, f"{prefix} pack", count=True, positive=True)
        moq = number(moq, f"{prefix} moq", count=True)
        price = number(price, f"{prefix} pack_price", unknown=True)
        needed = qty * per + spares
        packs = ceil_div(max(needed, moq), pack)
        ordered = packs * pack
        yield {
            "item": item, "buy_only_spares": spares, "needed": needed, "packs": packs, "ordered": ordered,
            "surplus": ordered - needed, "pack_price": price,
            "extension": None if price is None else packs * price,
        }
    if not seen:
        raise ValueError("BOM must contain at least one item")


def summarize(costs, qty, cap):
    missing = [label for label, cost in costs.items() if cost is None]
    known = sum((cost for cost in costs.values() if cost is not None), Decimal(0))
    total = None if missing else known
    status = "no_cap"
    if cap is not None:
        if known > cap:
            status = "over"
        else:
            status = "unknown" if missing else "within"
    return {
        "missing": missing, "known_subtotal": known, "total": total,
        "per_good": None if missing else (total / qty).quantize(
            Decimal("0.000001"), rounding=ROUND_HALF_UP),
        "cap_status": status,
        "headroom": None if missing or cap is None else cap - total,
    }


def compare(args, stream):
    if not re.fullmatch("[A-Z]{3}", args.currency):
        raise ValueError("--currency must be three uppercase letters")
    qty = number(args.qty, "--qty", count=True, positive=True)
    cap = None if args.cap is None else number(args.cap, "--cap")
    landed = number(args.landed, "--landed", unknown=True)
    lines = list(buy_lines(stream, qty, args.currency))
    costs = {"landed_charges": landed}
    costs.update({f"pack_price/{line['item']}": line["extension"] for line in lines})
    buy = dict(summarize(costs, qty, cap), lines=lines, landed_charges=landed)
    report = {
        "qty": qty, "currency": args.currency, "cap": cap,
        "buy": buy, "make": None, "buy_minus_make": None,
        "scope": "Single lot, zero stock, no surplus credit. Only entered costs are included.",
    }
    make_args = (args.setup, args.per_start, args.yield_rate)
    if all(arg is None for arg in make_args):
        return report
    if None in make_args:
        raise ValueError("supply --setup, --per-start and --yield-rate together")
    if any(line["buy_only_spares"] for line in lines):
        report["scope_warning"] = ("Line spares apply only to buy. Put shared finished spares "
                                   "in --qty instead and check that both options deliver the same output.")
    setup = number(args.setup, "--setup", unknown=True)
    per_start = number(args.per_start, "--per-start", unknown=True)
    rate = number(args.yield_rate, "--yield-rate", positive=True)
    if rate > 1:
        raise ValueError("--yield-rate must be at most 1")
    numerator, denominator = rate.as_integer_ratio()
    starts = ceil_div(qty * denominator, numerator)
    variable = None if per_start is None else starts * per_start
    make = summarize({"setup": setup, "per_start": variable}, qty, cap)
    report["make"] = dict(
        make, yield_rate=rate, starts=starts, setup=setup, per_start=per_start,
        variable=variable, expected_good=starts * rate,
        caution="Expected yield does not guarantee the target quantity or final spend.",
    )
    if buy["total"] is not None and make["total"] is not None:
        report["buy_minus_make"] = buy["total"] - make["total"]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("bom", type=Path, help="UTF-8 CSV file or - for stdin. Header " + ",".join(HEADER))
    parser.add_argument("--qty", required=True, help="target good units including common finished spares")
    parser.add_argument("--currency", required=True, help="single three-letter code, e.g. USD")
    parser.add_argument("--landed", required=True, help="additional buy charges for the lot, or ?")
    parser.add_argument("--cap", help="maximum lot spend")
    parser.add_argument("--setup", help="one-time make charge, or ?")
    parser.add_argument("--per-start", help="all-in variable cost per attempted unit, or ?")
    parser.add_argument("--yield-rate", help="expected good fraction per start, e.g. 0.90")
    args = parser.parse_args()
    try:
        source = (nullcontext(sys.stdin) if args.bom == Path("-") else
                  args.bom.open(encoding="utf-8-sig", newline=""))
        with localcontext() as ctx, source as stream:
            ctx.prec = 80
            report = compare(args, stream)
    except (ValueError, OSError, csv.Error) as err:
        parser.error(str(err))
    print(json.dumps(report, indent=2, default=lambda value: format(value, "f")))


if __name__ == "__main__":
    main()
