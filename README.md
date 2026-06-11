# Part 2 — RFM Segmentation & Retention Strategy

## Overview
Builds customer segments using RFM scores + non-RFM behavioural signals. Recommends targeted retention actions and prioritises campaign budget.

## Setup
```bash
pip install -r requirements.txt
```

## Run
```bash
python rfm_segmentation.py
```

## Outputs
- `segments.csv` — customer_id + segment_name + RFM features
- `charts/` — segment distribution + RFM distribution plots
- `retention_strategy.md` — strategy per segment + budget plan
- `manual_review_cases.md` — 10 specific ambiguous customer decisions

## Segments
| Segment | n | Churn Rate |
|---|---|---|
| Champions | 401 | 10.2% |
| Loyal Customers | 254 | 26.0% |
| New Customers | 120 | 19.2% |
| High-Value Unhappy | 76 | 28.9% |
| Discount-Sensitive | 177 | 50.8% |
| Potential Loyalists | 730 | 51.0% |
| At-Risk | 285 | 67.4% |
| Dormant | 357 | 89.9% |

## Non-RFM Signals Used
1. **Support signal** — `ticket_count_90d`, `negative_ticket_rate_90d`
2. **Web activity** — `sessions_30d`
3. **Discount dependency** — `avg_discount_pct_180d`
4. **Return behaviour** — `return_rate_180d`
