# Insight Proof Report: Core-4 BLS Demand-Supply Lens

## Scope

Current phase: Insight Proof only.

Working directory confirmed:

`C:\Users\joshu\AI_WORKSPACE\projects\euro_area_credit_demand_supply_lens`

Git status: not a Git repository.

No new ECB data was retrieved. This proof used only the existing Core-4 processed files:

- `data/processed/bls_core4_data_proof_sample.csv`
- `data/processed/bls_core4_latest_values.csv`

## Files Created

- `scripts/insight_proof_core4_lens.py`
- `data/processed/bls_core4_lens_chart_data.csv`
- `artifacts/insight_proof_core4_lens.png`
- `analysis/INSIGHT_PROOF_REPORT.md`

No README, license, release notes, public packaging, Git files, portfolio text, hard-loan-data merge, optional series, forward-looking series, or final Hero Artifact file name was created.

## Data Loaded Evidence

Core-4 input:

- Rows: 376.
- Columns: 9.
- Series count: 4.
- Observations per series: 94.
- First observation period: `2003-Q1`.
- Last observation period: `2026-Q2`.
- Latest period alignment: all four series end at `2026-Q2`.

Chart-ready output:

- File: `data/processed/bls_core4_lens_chart_data.csv`
- Rows: 376.
- Includes sign-aware fields for positive direction, negative direction, zero reference, broadly unchanged band, latest period, latest value, and latest interpretation.

PNG output:

- File: `artifacts/insight_proof_core4_lens.png`
- Design: four-row small multiple time-series chart.
- Includes zero line.
- Includes sign-aware row labels:
  - Supply: positive means tighter standards; negative means easier standards.
  - Demand: positive means stronger demand; negative means weaker demand.
- Includes latest-quarter markers and labels.
- Includes a `-1` to `+1` broadly unchanged reference band.

## Latest Core-4 Values

| Segment | Channel | Concept | Latest period | Latest value | Latest interpretation |
| --- | --- | --- | --- | ---: | --- |
| enterprise | supply | Credit standards for loans to enterprises | 2026-Q2 | 10.093858121838787 | net tightening |
| enterprise | demand | Loan demand by enterprises | 2026-Q2 | -1.9353543446823909 | net decline in demand |
| housing | supply | Credit standards for housing loans to households | 2026-Q2 | 1.9743856593717697 | net tightening |
| housing | demand | Demand for housing loans to households | 2026-Q2 | 0.26899191308152415 | broadly unchanged / near flat |

## Does the Chart Add Insight Beyond a Table?

Yes. The four-row time-series view adds useful context beyond the latest-value table:

- The latest supply readings are positive, but far below earlier tightening peaks visible in the history.
- Enterprise demand is slightly negative in the latest quarter after a prior weak stretch.
- Housing demand is near zero after much larger historical swings, including a pronounced earlier decline and later recovery.
- The synchronized zero line and sign-aware labels make it possible to compare direction without implying that supply and demand positives mean the same thing.

The visual is therefore more useful than a low-value table because it shows both latest direction and historical scale.

## Latest Reading: Demand Weakness, Supply Tightening, or Mixed?

The safest reading is mixed, with a supply-tightening component still visible.

Latest `2026-Q2` BLS survey balances show:

- Enterprise and housing credit standards are both above zero, meaning net tightening.
- Enterprise loan demand is slightly below zero, meaning net decline in demand.
- Housing loan demand is near zero and positive, meaning broadly unchanged / slight net increase.

This does not support a clean demand-only or supply-only reading.

## Safest Useful Wording

Recommended bounded wording:

"The ECB BLS Core-4 survey balances point to a mixed credit picture: credit standards remain on the tightening side for both enterprises and housing, while demand is uneven and close to flat rather than uniformly weak."

Keep the phrase "survey balances" visible near the chart.

## Recommended Hero Artifact Design

Proceed with a refined version of the four-row small multiple as the Hero Artifact design.

Recommended refinements for the Hero pass:

- Keep full-history context and latest-quarter labels.
- Keep the zero line and sign-aware channel labels.
- Consider adding a compact right-side latest-quarter summary, but do not replace the historical context.
- Keep the title bounded and neutral.
- Keep source and interpretation notes short and visible.

## What Must Not Be Claimed

- Do not claim realized lending volumes changed by these amounts.
- Do not describe BLS balances as hard credit quantities.
- Do not call this a forecast.
- Do not call this investment advice.
- Do not rank banks or countries.
- Do not label this a validated credit-stress score.
- Do not claim a credit crisis from BLS alone.
- Do not mix this chart with loan-stock, loan-flow, or financing-cost data in the same proof step.

## Decision

PROCEED TO HERO ARTIFACT.

## Exact Recommended Next Step

Create the final Hero Artifact PNG and supporting CSV from the Core-4 series only, using the four-row small-multiple design as the base. The Hero pass should polish spacing, typography, latest-value labels, and source notes, while preserving the current sign-aware interpretation boundaries.
