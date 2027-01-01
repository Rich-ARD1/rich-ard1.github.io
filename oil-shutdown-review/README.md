# Nigeria Oil Shutdown Review

What output drops at five Nigerian export terminals cost since 2022, and which fix would have saved the most. By Richard Uyah.

![Overview](images/overview.jpg)

**[Open the interactive review](https://rich-ard1.github.io/oil-shutdown-review/)**

**Short version:** I found 21 big drops between January 2022 and November 2026, adding up to about 145 million barrels worth about $13 billion at the prices of the time, before costs, tax and royalty. Storage tanks are the obvious fix, but they barely help in a long stop. At Forcados, a one-million-barrel tank would have kept 13% of the lost oil. A second route carrying 50,000 barrels a day would have kept 48%.

## How it works
1. **Usual output** is the middle value of a terminal's better months over the past year.
2. **A drop** starts when a month falls more than 15% below usual and ends when output is back within 10%. After 12 months without recovery, the lower level becomes the new usual.
3. **Cost** is lost barrels times that month's Brent price.
4. **Fixes** are replayed against the same drops. A tank fills once per drop. A route carries its capacity every day. Revived wells add new oil, but stop when their terminal stops.

## Results by terminal
| Terminal | Barrels lost | Kept by a 1m barrel tank | Kept by a 50,000 a day route |
|---|---|---|---|
| Forcados | 63.8m | 13% | 48% |
| Bonny | 35.2m | 9% | 57% |
| Qua Iboe | 27.4m | 18% | 85% |
| Brass | 14.5m | 16% | 100% |
| Escravos | 4.0m | 43% | 100% |

## The satellite test
I also tested whether NASA night images of gas flames could reveal shutdowns.

- **It worked for some known events.** Three flames near Nembe disappeared between 15 and 18 October 2021 and returned on 21 November. Shell declared a disruption on that pipeline on 25 October and lifted it on 22 November.
- **It failed as a general tool.** The flames did not follow ordinary changes in output at Bonny or Brass, and a search without known dates did little better than chance. Rainy-season cloud hides flames for weeks.

So it is useful as evidence about a known shutdown, and not as an alarm.

## What is in here
| File | What it does |
|---|---|
| `index.html` | The interactive review |
| `analysis.py` | Finds and prices the drops, and compares the fixes |
| `data/terminal_output.csv` | Monthly output by terminal |
| `data/brent_monthly.csv` | Monthly Brent price |
| `data/drops.csv` | Every drop found, written by `analysis.py` |

## Limits
- Monthly averages hide short stops. For 2025 this finds 9 million barrels lost at five terminals, while the regulator reported about 43 million deferred nationwide from all causes.
- Some drops may be planned maintenance or field decline. The public figures do not say.
- Bonny and Brass were already low in January 2022, so their losses are understated.
- December 2022, November 2023 and December 2023 are missing. Figures for 2026 are provisional.
- I found no reliable public price for tanks or an export route, so those results show oil kept, not profit.
- The idle well figures assume output falls 15% a year.

## Sources
- Output by terminal: [Nigerian Upstream Petroleum Regulatory Commission](https://www.nuprc.gov.ng/reports/oil-production-report). The 2022 and 2023 figures come from stored copies of its earlier files, which are no longer on its site.
- Brent prices: [US Energy Information Administration via DataHub](https://github.com/datasets/oil-prices).
- Gas flames: NASA FIRMS, VIIRS active fire data.
- Idle well costs: Seplat Energy, first half of 2026 (73 wells, 75,000 barrels of oil equivalent a day, $109 million).

Independent work based on public data. Not affiliated with any company named here.
