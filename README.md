# Euro Area Credit Demand-Supply Lens

A compact ECB Bank Lending Survey lens that compares euro area credit standards and loan demand for enterprises and housing loans.

This is a follow-up to the Euro Area Credit Pulse Card. The earlier project compared loan-stock and financing-cost indicators; this project adds a BLS survey-based demand-supply view.

![Euro Area BLS Core-4 Demand-Supply Lens](artifacts/euro_area_bls_core4_demand_supply_lens.png)

The ECB BLS Core-4 survey balances point to a mixed demand-supply reading in 2026 Q2: credit standards remain on the tightening side for both enterprises and housing, while demand is uneven and close to flat rather than uniformly weak.

Data source: ECB Bank Lending Survey via ECB Data API. The indicators are quarterly weighted net percentages / survey balances.

Positive credit standards indicate net tightening; positive loan demand indicates stronger reported demand. These are qualitative survey indicators, not realized lending volumes.

## Files

- `artifacts/euro_area_bls_core4_demand_supply_lens.png`
- `data/processed/euro_area_bls_core4_demand_supply_lens.csv`
- `scripts/build_hero_artifact_core4_lens.py`

## Limitations

No forecasts, investment signals, bank rankings, country risk rankings, or validated credit-stress scores are implied.
