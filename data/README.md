# Data behind the exhibits

Snapshot of 16 November 2026, taken from the documents in this repository. `python3 tools/build_figures.py` redraws every exhibit from these files, and the [interactive page](https://closeofbusiness.github.io/AI-Productive-Bubble/) reads them directly.

| File | Rows | What it holds | Taken from |
|---|---|---|---|
| `episodes.csv` | 17 | Each boom, its dates, whether it founded a new business, and the price fall where one was measured | `01` §2, `research/episodes/` |
| `fibre_streaming.csv` | 4 | US internet transit prices and the modelled cost of delivering a month of viewing | `01` §2 (H10), `03` §2 |
| `ai_price.csv` | 1 | The yearly fall in the price of a fixed level of AI performance | `03` §1 and §2, `05` §3.2 |
| `chains.csv` | 61 | Each business idea, its round, industry and verdict, who it is for (`new_customer`) and what holds it back or why it fails (`note`) | `07` |
| `blocker_classes.csv` | 14 | Each class of blocker and what removed it elsewhere | `08`, headline and class table |
| `interpreting_prices.csv` | 5 | Posted prices for machine interpreting, and the threshold | `07` (K05), `08` |
| `forecasts.csv` | 160 | Each draft forecast's probability, reference probability, date and status, and a shortened `statement`. The binding wording is in `09` | `09`, after its fix passes |

Notes

- `episodes.csv`: 13 booms were studied in depth. The other four are the cases, out of nine scouted more lightly, that founded a new business. Five more were tested and rejected (`01` §2).
- `chains.csv`: rounds 1 to 6 are the groups K, C, D, G, I and N in `07`; they are not the "waves" that `07` and `09` number. Industries use the 25 systems defined in `11` §2.1; the coding sheet itself is a working file that is not published.
- `forecasts.csv`: chain `Q01` is the quality test for machine interpreting, not a business idea, so it is not in `chains.csv`.
