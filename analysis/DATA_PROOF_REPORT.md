# Data Proof Report: ECB BLS Enterprise Sample

## Scope

Current phase: narrow Data Proof only.

Working directory confirmed:

`C:\Users\joshu\AI_WORKSPACE\projects\euro_area_credit_demand_supply_lens`

Objective: retrieve only two official ECB Bank Lending Survey euro area enterprise time series, verify whether the returned data and metadata can support a compact demand-supply lens, and stop before charting.

## Source Routes Tested

- Official ECB Data API display-key route initially tested:
  - `https://data-api.ecb.europa.eu/service/data/BLS/BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET?format=csvdata`
  - Result: HTTP 400. The API path already contains the `BLS` dataflow, so the request key must use the dimension key without the leading `BLS.` prefix.
- Official ECB Data API route used successfully:
  - `https://data-api.ecb.europa.eu/service/data/BLS/Q.U2.ALL.O.E.Z.B3.ST.S.WFNET?format=csvdata`
  - `https://data-api.ecb.europa.eu/service/data/BLS/Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET?format=csvdata`
- Official ECB metadata/documentation checked:
  - ECB BLS Data Portal structure for BLS dimensions.
  - ECB BLS user guide for series keys, aggregation methods, and sign interpretation.

The returned CSV `KEY` column confirms the full official display keys.

## Files Created

- `scripts/data_proof_bls_enterprise_sample.py`
- `data/raw/bls_enterprise_credit_standards_wfnet.csv`
- `data/raw/bls_enterprise_loan_demand_wfnet.csv`
- `data/processed/bls_enterprise_data_proof_sample.csv`
- `analysis/DATA_PROOF_REPORT.md`

No README, license, release notes, Git repository, public packaging, or artifact image was created.

## Retrieval Results

### 1. Credit standards for loans to enterprises

- Series key: `BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET`
- Retrieval succeeded: yes.
- Raw file: `data/raw/bls_enterprise_credit_standards_wfnet.csv`
- Observations: 94.
- First observation period: `2003-Q1`.
- Last observation period: `2026-Q2`.
- Latest observation value: `10.093858121838787`.
- Unit/measure: `PC`; unit multiplier `0`.
- Key available columns: `KEY`, `FREQ`, `REF_AREA`, `BANK_SELECTION`, `BLS_ITEM`, `BLS_COUNT`, `BLS_COUNT_DETAIL`, `TIME_HORIZON`, `EFFECT_DOMAIN`, `MARKET_ROLE`, `BLS_AGG_METHOD`, `TIME_PERIOD`, `OBS_VALUE`, `TITLE`, `TITLE_COMPL`, `UNIT`, `UNIT_MULT`.
- Available label/metadata fields include: `TITLE`, `TITLE_COMPL`, `OBS_STATUS`, `OBS_CONF`, `TIME_FORMAT`, `COLLECTION`, `DECIMALS`, `UNIT`, `UNIT_MULT`.
- Metadata match: matches intended concept.

Metadata evidence:

- `FREQ=Q`
- `REF_AREA=U2`
- `BANK_SELECTION=ALL`
- `BLS_ITEM=O`
- `BLS_COUNT=E`
- `BLS_COUNT_DETAIL=Z`
- `TIME_HORIZON=B3`
- `EFFECT_DOMAIN=ST`
- `MARKET_ROLE=S`
- `BLS_AGG_METHOD=WFNET`
- `TITLE=Credit standards-Overall-Enterprise`

### 2. Loan demand by enterprises

- Series key: `BLS.Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET`
- Retrieval succeeded: yes.
- Raw file: `data/raw/bls_enterprise_loan_demand_wfnet.csv`
- Observations: 94.
- First observation period: `2003-Q1`.
- Last observation period: `2026-Q2`.
- Latest observation value: `-1.9353543446823909`.
- Unit/measure: `PC`; unit multiplier `0`.
- Key available columns: `KEY`, `FREQ`, `REF_AREA`, `BANK_SELECTION`, `BLS_ITEM`, `BLS_COUNT`, `BLS_COUNT_DETAIL`, `TIME_HORIZON`, `EFFECT_DOMAIN`, `MARKET_ROLE`, `BLS_AGG_METHOD`, `TIME_PERIOD`, `OBS_VALUE`, `TITLE`, `TITLE_COMPL`, `UNIT`, `UNIT_MULT`.
- Available label/metadata fields include: `TITLE`, `TITLE_COMPL`, `OBS_STATUS`, `OBS_CONF`, `TIME_FORMAT`, `COLLECTION`, `DECIMALS`, `UNIT`, `UNIT_MULT`.
- Metadata match: matches intended concept.

Metadata evidence:

- `FREQ=Q`
- `REF_AREA=U2`
- `BANK_SELECTION=ALL`
- `BLS_ITEM=O`
- `BLS_COUNT=E`
- `BLS_COUNT_DETAIL=Z`
- `TIME_HORIZON=B3`
- `EFFECT_DOMAIN=ZZ`
- `MARKET_ROLE=D`
- `BLS_AGG_METHOD=WFNET`
- `TITLE=Loan demand-Overall-Enterprise`

## Normalized CSV

Output: `data/processed/bls_enterprise_data_proof_sample.csv`

Rows: 188.

Columns:

- `series_key`
- `concept_label`
- `channel_candidate`
- `obs_period`
- `obs_value`
- `unit_or_measure`
- `metadata_match_status`
- `sign_interpretation_status`

## Sign Interpretation

Status: resolved enough for charting, using official ECB BLS documentation.

- For credit standards net percentages, positive values indicate net tightening and negative values indicate net easing.
- For loan demand net percentages, positive values indicate net increase in demand and negative values indicate net decline in demand.
- The ECB user guide notes that euro area net percentages from `-1` to `+1` are generally described as broadly unchanged.

Important boundary: these are qualitative survey balances/indicators, not realized loan quantities, forecasts, investment signals, country rankings, bank risk rankings, or a validated stress score.

## Side-by-Side Lens Check

The two series can be placed side by side without misleading the viewer if the chart labels the directional meaning clearly. They share the same frequency, reference area, bank selection, enterprise counterpart, backward-looking three-month horizon, aggregation method, and unit. They differ in the intended dimensions: supply uses `EFFECT_DOMAIN=ST` and `MARKET_ROLE=S`; demand uses `EFFECT_DOMAIN=ZZ` and `MARKET_ROLE=D`.

The chart must not imply that supply and demand values are hard lending volumes. It should label the two channels separately because positive values mean different economic things: tighter standards on the supply side, stronger demand on the demand side.

## Preliminary Bounded Observation

For this enterprise-only sample, the latest returned period is `2026-Q2`. The credit-standards series is positive (`10.09`), while the enterprise loan-demand series is slightly negative (`-1.94`). Bounded reading: this two-series sample is consistent with reported net tightening of enterprise credit standards and a small net decline in enterprise loan demand in the latest observation. This is not yet a full euro area demand-supply lens.

## Decision

PROCEED TO CORE 4 DATA PROOF.

## Exact Next Step

Retrieve the two housing-loan household core series using the same narrow proof method:

- `BLS.Q.U2.ALL.Z.H.H.B3.ST.S.WFNET`
- `BLS.Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET`

Then verify that their metadata, signs, observation coverage, and unit match the enterprise pair closely enough for a 4-series PNG plus CSV.
