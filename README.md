# Mayr-Melnhof | WACC & Capital Structure

Academic group case · FH Wiener Neustadt · November 2026

## Executive summary
Estimated nominal EUR WACC as of 30 September 2026: **7.65%** (scenario range **6.87%–8.45%**).

| Metric | Reported result |
|---|---:|
| Median unlevered beta | 0.6715 |
| Target relevered beta | 0.8516 |
| Target D/E | 26.82% |
| Equity / debt weights | 78.85% / 21.15% |
| Cost of equity | 8.56% |
| Pre-tax debt cost | 5.49% |
| Tax shield rate | 22.20% |

## My contribution
My assigned workstream covered company analysis, comparable-company screening, beta estimation, capital structure and source documentation. Final WACC integration was collaborative.

18 external candidates were screened, 14 tested and 10 retained. The model used 60 aligned monthly stock and market returns, beta significance, liquidity and R² checks. Peer unlevered betas and median D/E were used to derive target beta and financing weights.

## Workflow
Company analysis → peer screening → regression → unlevering/relevering → capital weights → integrated cost of equity and debt → WACC and scenarios.

## Scenario results
| Low | Base | High |
|---:|---:|---:|
| 6.87% | 7.65% | 8.45% |

![WACC scenarios](figures/wacc_scenarios.svg)

## Repository guide
- [Methodology](docs/methodology.md)
- [Key metrics](data/key_metrics.csv)
- [Scenario data](data/scenarios.csv)
- [Chart script](scripts/plot_results.py)

Run `pip install -r requirements.txt` then `python scripts/plot_results.py` to generate a PNG chart locally. The script reproduces summary visuals, not the underlying regressions.

## Attribution and limitations
Group 4, FH Wiener Neustadt, Strategic Corporate Finance and Financial Steering, presentation dated 26 November 2026. Academic work, not investment advice. Original group deliverables and licensed LSEG inputs are excluded pending redistribution clearance. Scenario ranges are not confidence intervals.
