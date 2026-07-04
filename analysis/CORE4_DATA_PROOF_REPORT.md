# Core-4 Data Proof Report: ECB BLS Demand-Supply Sample

## Scope

Current phase: Core 4 Data Proof only.

Working directory confirmed:

`C:\Users\joshu\AI_WORKSPACE\projects\euro_area_credit_demand_supply_lens`

Git status: not a Git repository.

Objective: retrieve the two missing official ECB BLS housing-loan household series, combine them with the already verified enterprise pair, and test whether the four series can support a compact demand-supply lens. No final PNG or publication shell was created.

## Source Routes Tested

Official ECB API housing routes tested successfully:

- `https://data-api.ecb.europa.eu/service/data/BLS/Q.U2.ALL.Z.H.H.B3.ST.S.WFNET?format=csvdata`
- `https://data-api.ecb.europa.eu/service/data/BLS/Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET?format=csvdata`

Existing enterprise raw CSV files from the prior proof were reused locally:

- `data/raw/bls_enterprise_credit_standards_wfnet.csv`
- `data/raw/bls_enterprise_loan_demand_wfnet.csv`

Official metadata/sign sources:

- ECB API returned CSV metadata columns, including `KEY`, BLS dimensions, `TITLE`, `TITLE_COMPL`, `UNIT`, and `UNIT_MULT`.
- ECB BLS user guide for BLS net percentage interpretation, sign direction, and Data Portal structure.

## Files Created or Updated

- Created: `scripts/data_proof_bls_core4_sample.py`
- Created: `data/raw/bls_housing_credit_standards_wfnet.csv`
- Created: `data/raw/bls_housing_loan_demand_wfnet.csv`
- Created: `data/processed/bls_core4_data_proof_sample.csv`
- Created: `data/processed/bls_core4_latest_values.csv`
- Created: `analysis/CORE4_DATA_PROOF_REPORT.md`

No README, license, release notes, Git repository, public packaging, hard-credit-data merge, or Hero Artifact PNG was created.

## Housing Retrieval Results

### 1. Credit standards for housing loans to households

- Series key: `BLS.Q.U2.ALL.Z.H.H.B3.ST.S.WFNET`
- Retrieval succeeded: yes.
- Raw file: `data/raw/bls_housing_credit_standards_wfnet.csv`
- Observations: 94.
- First observation period: `2003-Q1`.
- Last observation period: `2026-Q2`.
- Latest observation period: `2026-Q2`.
- Latest observation value: `1.9743856593717697`.
- Unit/measure: `PC`; unit multiplier `0`.
- Key available columns: `KEY`, `FREQ`, `REF_AREA`, `BANK_SELECTION`, `BLS_ITEM`, `BLS_COUNT`, `BLS_COUNT_DETAIL`, `TIME_HORIZON`, `EFFECT_DOMAIN`, `MARKET_ROLE`, `BLS_AGG_METHOD`, `TIME_PERIOD`, `OBS_VALUE`, `TITLE`, `TITLE_COMPL`, `UNIT`, `UNIT_MULT`.
- Available label/metadata fields include: `TITLE`, `TITLE_COMPL`, `OBS_STATUS`, `OBS_CONF`, `TIME_FORMAT`, `COLLECTION`, `DECIMALS`, `UNIT`, `UNIT_MULT`.
- Metadata match: matches intended concept.

Metadata evidence:

- `FREQ=Q`
- `REF_AREA=U2`
- `BANK_SELECTION=ALL`
- `BLS_ITEM=Z`
- `BLS_COUNT=H`
- `BLS_COUNT_DETAIL=H`
- `TIME_HORIZON=B3`
- `EFFECT_DOMAIN=ST`
- `MARKET_ROLE=S`
- `BLS_AGG_METHOD=WFNET`
- `TITLE=Credit standards-Household`
- `TITLE_COMPL` identifies euro area changing composition, all banks, household counterpart, loans for house purchase, backward-looking three months, credit standards, loan supply, and weighted net percentage.

### 2. Demand for housing loans to households

- Series key: `BLS.Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET`
- Retrieval succeeded: yes.
- Raw file: `data/raw/bls_housing_loan_demand_wfnet.csv`
- Observations: 94.
- First observation period: `2003-Q1`.
- Last observation period: `2026-Q2`.
- Latest observation period: `2026-Q2`.
- Latest observation value: `0.26899191308152415`.
- Unit/measure: `PC`; unit multiplier `0`.
- Key available columns: `KEY`, `FREQ`, `REF_AREA`, `BANK_SELECTION`, `BLS_ITEM`, `BLS_COUNT`, `BLS_COUNT_DETAIL`, `TIME_HORIZON`, `EFFECT_DOMAIN`, `MARKET_ROLE`, `BLS_AGG_METHOD`, `TIME_PERIOD`, `OBS_VALUE`, `TITLE`, `TITLE_COMPL`, `UNIT`, `UNIT_MULT`.
- Available label/metadata fields include: `TITLE`, `TITLE_COMPL`, `OBS_STATUS`, `OBS_CONF`, `TIME_FORMAT`, `COLLECTION`, `DECIMALS`, `UNIT`, `UNIT_MULT`.
- Metadata match: matches intended concept.

Metadata evidence:

- `FREQ=Q`
- `REF_AREA=U2`
- `BANK_SELECTION=ALL`
- `BLS_ITEM=Z`
- `BLS_COUNT=H`
- `BLS_COUNT_DETAIL=H`
- `TIME_HORIZON=B3`
- `EFFECT_DOMAIN=ZZ`
- `MARKET_ROLE=D`
- `BLS_AGG_METHOD=WFNET`
- `TITLE=Loan demand-Household`
- `TITLE_COMPL` identifies euro area changing composition, all banks, household counterpart, loans for house purchase, backward-looking three months, loan demand, and weighted net percentage.

## Core-4 Normalized Output

Output: `data/processed/bls_core4_data_proof_sample.csv`

- Rows: 376.
- Series count: 4.
- Observations per series: 94.
- Coverage for all four series: `2003-Q1` to `2026-Q2`.
- Columns: `series_key`, `concept_label`, `segment`, `channel_candidate`, `obs_period`, `obs_value`, `unit_or_measure`, `metadata_match_status`, `sign_interpretation_status`.

## Latest-Values Table

Output: `data/processed/bls_core4_latest_values.csv`

| Segment | Channel | Concept | Latest period | Latest value |
| --- | --- | --- | --- | ---: |
| enterprise | supply | Credit standards for loans to enterprises | 2026-Q2 | 10.093858121838787 |
| enterprise | demand | Loan demand by enterprises | 2026-Q2 | -1.9353543446823909 |
| housing | supply | Credit standards for housing loans to households | 2026-Q2 | 1.9743856593717697 |
| housing | demand | Demand for housing loans to households | 2026-Q2 | 0.26899191308152415 |

## Sign Interpretation

Status: resolved enough for a sign-aware chart.

- Positive credit standards values mean net tightening; negative values mean net easing.
- Positive loan demand values mean net increase in demand; negative values mean net decline.
- ECB BLS values are qualitative survey balances/indicators, not hard credit quantities.

## Comparability Check

The four series are comparable enough for a compact side-by-side lens if the visual keeps supply and demand labels separate.

Shared properties:

- Quarterly frequency.
- Euro area changing composition (`U2`).
- All banks.
- Backward-looking three-month horizon (`B3`).
- Weighted net percentage aggregation (`WFNET`).
- Unit `PC`, multiplier `0`.
- Same observation coverage: `2003-Q1` to `2026-Q2`.
- Same latest period: `2026-Q2`.

Important visual boundary: positive values have different economic meanings across channels. A positive supply-channel value means tighter standards; a positive demand-channel value means stronger reported demand. The visual should not place all positive values under a single "better/worse" color rule.

## Preliminary Bounded Observation

In the latest returned quarter, `2026-Q2`, all four series are usable and aligned. The sample shows positive credit-standards balances for both enterprises and housing, a slightly negative enterprise-demand balance, and a near-zero positive housing-demand balance. Bounded interpretation: the Core-4 sample can support a sign-aware view of mixed demand-supply conditions, with reported standards still on the tightening side and demand not uniformly weak across the two segments.

This is not a claim about realized lending volumes, a forecast, an investment signal, a credit-crisis diagnosis, a country ranking, a bank risk ranking, or a validated credit-stress score.

## Decision

PROCEED TO INSIGHT PROOF.

## Exact Recommended Next Step

Use `data/processed/bls_core4_data_proof_sample.csv` and `data/processed/bls_core4_latest_values.csv` to run a small Insight Proof: test a sign-aware four-panel or four-row visual using the Core-4 series only, with explicit labels for supply tightening/easing and demand increase/decline. Keep the next step exploratory and stop before any public-facing Hero Artifact language is finalized.
