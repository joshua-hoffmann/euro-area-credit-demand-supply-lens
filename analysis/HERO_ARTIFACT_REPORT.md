# Hero Artifact Report: Euro Area BLS Core-4 Demand-Supply Lens

## Files Created

- `scripts/build_hero_artifact_core4_lens.py`
- `artifacts/euro_area_bls_core4_demand_supply_lens.png`
- `data/processed/euro_area_bls_core4_demand_supply_lens.csv`
- `analysis/HERO_ARTIFACT_REPORT.md`

## Data Used

Input data:

- `data/processed/bls_core4_lens_chart_data.csv`

No new data was retrieved. The artifact uses only the four proven ECB BLS Core-4 series:

- Enterprise credit standards / supply.
- Enterprise loan demand / demand.
- Housing credit standards / supply.
- Housing loan demand / demand.

Loaded data evidence:

- Rows loaded: 376.
- Input columns: 16.
- Series count: 4.
- Observations per series: 94.
- First observation period: `2003-Q1`.
- Last observation period: `2026-Q2`.
- Latest period alignment: all four series end at `2026-Q2`.

Final supporting CSV:

- File: `data/processed/euro_area_bls_core4_demand_supply_lens.csv`
- Rows: 376.
- Columns: 18.
- Series count: 4.

## Chart Design

The final Hero Artifact is a polished four-row small-multiple PNG with:

- Full-history context from `2003-Q1` to `2026-Q2`.
- A zero line in each panel.
- Sign-aware labels for each channel:
  - Supply: positive means tighter standards; negative means easier standards.
  - Demand: positive means stronger demand; negative means weaker demand.
- Latest-quarter markers on the lines.
- A right-side latest-value column to avoid label collisions with the series lines.
- A compact latest-quarter summary:
  - `2026 Q2: standards remain on the tightening side; demand is uneven and close to flat.`
- A short source and boundary footer.

## Latest Core-4 Values

| Segment | Channel | Concept | Latest period | Latest value | Latest interpretation |
| --- | --- | --- | --- | ---: | --- |
| enterprise | supply | Enterprise credit standards | 2026-Q2 | 10.093858121838787 | net tightening |
| enterprise | demand | Enterprise loan demand | 2026-Q2 | -1.9353543446823909 | net decline in demand |
| housing | supply | Housing credit standards | 2026-Q2 | 1.9743856593717697 | net tightening |
| housing | demand | Housing loan demand | 2026-Q2 | 0.26899191308152415 | broadly unchanged |

## Strongest Bounded Insight

The artifact supports a mixed ECB BLS survey-balance reading: credit standards remain on the tightening side for both enterprises and housing, while loan demand is uneven and close to flat rather than uniformly weak.

This remains a survey-balance interpretation only.

## Claim Boundaries

- Do not present BLS values as realized lending volumes.
- Do not claim a credit crisis.
- Do not claim a validated credit-stress score.
- Do not describe the chart as a forecast.
- Do not frame it as investment advice.
- Do not rank banks or countries.
- Do not merge this artifact with hard loan quantity, flow, or rate data.
- Do not add optional consumer credit or forward-looking BLS series without a separate proof.

## Validation

- PNG exists and is non-empty.
- Supporting CSV exists.
- Supporting CSV has exactly four series.
- Latest period is aligned across all four series.
- Sign-aware wording is visible in the chart.
- Wording remains bounded and survey-based.
- Git remains absent / not initialized.
- No README, license, release notes, public packaging, portfolio text, or GitHub files were created.

## Hero Artifact Status

Hero Artifact is complete.

## Exact Next Supervisor Decision Needed

Decide whether to freeze this PNG/CSV pair as the project Hero Artifact, or request one visual revision before any separate portfolio/publication phase.
