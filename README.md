# Euro Area Credit Demand-Supply Lens

Compact source-bounded ECB Bank Lending Survey lens comparing euro area credit standards and loan demand for enterprises and housing loans.

This is the second project in the Euro Area Credit Conditions mini-series. The earlier Credit Pulse Card compares loan-stock and financing-cost indicators; this project adds a survey-based demand-supply view.

## Project question

How do selected ECB Bank Lending Survey balances separate credit-supply and credit-demand signals in the euro area?

## Main artifact

![Euro Area BLS Core-4 Demand-Supply Lens](artifacts/euro_area_bls_core4_demand_supply_lens.png)

## Bounded insight

The ECB BLS Core-4 survey balances point to a mixed demand-supply reading in 2026 Q2: credit standards remain on the tightening side for both enterprises and housing, while demand is uneven and close to flat rather than uniformly weak.

This is a source-bounded survey reading, not a credit-stress score or forecast.

## Data and source boundary

Data source: ECB Bank Lending Survey via ECB Data API.

The indicators are quarterly weighted net percentages or survey balances.

Positive credit standards indicate net tightening. Positive loan demand indicates stronger reported demand.

These are qualitative survey indicators, not realized lending volumes.

## Series position

- Project 1: Credit Pulse Card - selected loan-stock and financing-cost indicators.
- Project 2: Demand-Supply Lens - BLS survey balances for credit standards and loan demand.
- Project 3: Monetary Transmission Lens - enterprise financing costs, BLS balances, and NFC loan growth.

## Files

- `artifacts/euro_area_bls_core4_demand_supply_lens.png` - main visual artifact
- `data/processed/euro_area_bls_core4_demand_supply_lens.csv` - values used in the lens
- `scripts/build_hero_artifact_core4_lens.py` - artifact build script

## Limitations

No forecasts, investment signals, bank rankings, country risk rankings, policy recommendations, or validated credit-stress scores are implied.