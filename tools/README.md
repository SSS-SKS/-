# Battery recycling calculator

[中文研究网页](https://sss-sks.github.io/-/) · [研究说明](../README.md) · [MIT license](LICENSE)

How much material reaches recovery, and what collection rate would meet a given target? Run [recycle.py](recycle.py) with Python 3.10+ and the standard library. The script is self-contained. Run these commands from the repository root.

```sh
python tools/recycle.py
python tools/recycle.py --c 0.9 --target 0.70
python tools/recycle.py --csv tools/scenarios.csv > results.csv
python -m unittest discover -s tools -v
```

| Input | Meaning | Default |
| --- | --- | ---: |
| c | Fraction entering the collection chain | 0.80 |
| gamma | Fraction routed to the effective process after collection | 0.95 |
| r | Yield for the target element in that process | 0.85 |
| target | Desired overall recovery fraction | 0.70 |
| electricity | Purchased electricity in MWh per tonne processed | 0.60 |
| factor | Electricity emissions factor in t CO₂/MWh | 0.50 |
| other | Other net emissions in t CO₂ per tonne processed | 0.14 |

Keep a consistent element mass basis across successive stages. Overall recovery is `c × gamma × r`. The maximum achievable by raising collection alone is `gamma × r`. A target above that ceiling returns JSON `null` or an empty CSV cell for the minimum collection fraction. For the default scenario, the ceiling is 80.75% and a 70% target requires about 86.69% collection. Enterprise intensity equals `electricity × factor + other`. The two calculations have different denominators.

Use [scenarios.csv](scenarios.csv) as the UTF-8 template. Rates are fractions between 0 and 1. Only other net emissions may be negative. Keep the original column order. The CLI validates all rows before writing output. The four rows illustrate baseline, higher collection, combined changes and an unreachable target.

These are conditional examples, not national recycling statistics or life-cycle emissions savings. Tests compare the calculator with 2,183 rows from four archived CSV files in [research/model](../research/model/).

MIT covers this directory only. The report materials, reference data and figures outside this directory retain their respective terms.
