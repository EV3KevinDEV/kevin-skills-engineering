# Compare one lot

Run [cost.py](../scripts/cost.py) from the skill directory with Python 3.10+ and the standard library. The examples use fictional numbers. Supply one buy bill of materials (BOM) and, optionally, a **separate** make estimate for the same good output. The script reads local inputs and prints JSON.

## Buy or make

Save the following UTF-8 CSV as `bom.csv`. Keep the header and field order.

```csv
item,currency,per_unit,spares,pack,moq,pack_price
dial,USD,1,0,10,150,60
```

```sh
python scripts/cost.py bom.csv --qty 120 --currency USD --landed 30 --setup 240 --per-start 4 --yield-rate 0.80 --cap 900
```

Buying requires 15 packs, leaves 30 surplus and costs USD 930. Making requires 150 planned starts and costs USD 840. The positive `buy_minus_make` of USD 90 favors making on modeled cost. Only the make plan fits the USD 900 cap. Check the effect of lower yield and availability of production time before committing.

## Pack and minimum order rules

This PowerShell example pipes a buy-only BOM through `-` for standard input.

```powershell
@('item,currency,per_unit,spares,pack,moq,pack_price','insert,USD,2,4,25,50,20') | python scripts/cost.py - --qty 40 --currency USD --landed 12
```

Each `item` must be unique. Consolidate identical orders before applying minimums. Use one three-letter uppercase currency code throughout. Use nonnegative plain decimals with a leading digit and at most 12 digits on each side of the point. Counts must be whole numbers.

- `needed = qty × per_unit + spares`. Line spares apply once to the buy route only. Include common finished spares in --qty and leave them out of line spares. Include any make-specific component allowance in its cost model. Here 40 good units need 84 pieces including four spares.
- `packs = ceil(max(needed, moq) / pack)`. Both minimum order quantity and pack size are in pieces. Quantity, pieces per unit and pack size must be positive. The example orders four packs of 25, leaving 16 beyond the requested spares.
- `pack_price` buys a whole pack. Use a pack size of one for singles. Add `--landed` once for all additional freight, duty, tax and other buy charges. Here the total is USD 92. Enter 0 for confirmed zero charges.
- Provide all three make flags together. Plan `ceil(qty / yield_rate)` starts at a yield greater than zero and at most one. Charge setup once plus the full variable cost of every start, including any materials. The buy BOM never rolls into make.

## Read the result

Use `?` for unpriced packs, additional charges, setup or per-start cost. A blank pack price also counts as missing. Check `missing` and `known_subtotal` first. Incomplete totals and dependent comparisons are `null`. With an optional lot cap, incomplete costs return `unknown` unless known costs alone already exceed it. A complete total equal to the cap is `within`. Negative `headroom` is a shortfall. Monetary amounts are decimal strings. Only `per_good` rounds to six places. Exit 0 includes partial results. Invalid input exits 2.

Assume zero starting stock and no credit for excess. Bypass the helper if stock, price basis or order multiples differ. For minimum M then increments I from that minimum use M + I × ceil(max(0, net − M) / I) for positive net demand. Expected yield cannot guarantee a shipment or bound final cost. Verify quotes, price tiers, availability, currency conversions, payment dates and capacity separately. Rerun across plausible volumes and yields with the appropriate charges for each case. Order and yield rounding can change the ranking.
