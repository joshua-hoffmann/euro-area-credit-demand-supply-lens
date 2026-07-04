# ECB BLS Data Proof Plan

## Purpose

Run a small official-source-only proof before building any pipeline. The proof should establish whether ECB Bank Lending Survey data can support a compact euro area demand-supply lens as PNG plus CSV.

## Likely ECB/BLS Source Route

- Human route: ECB BLS webpage -> "Analyse the results" -> "BLS data" -> ECB Data Portal dataset `BLS` / Bank Lending Survey Statistics.
- Programmatic route to test: ECB Data API data endpoint using `https://data-api.ecb.europa.eu/service/data/BLS/{series_key}?format=csvdata`.
- Metadata route to test: ECB Data Portal "Data structure" for BLS, plus ECB Data API datastructure endpoint for `ECB_BLS1` if needed.
- Do not retrieve the full BLS dataset during proof; retrieve only a narrow sample of candidate series.

## Target Concepts and Expected Series Categories

Core candidate concepts, to be verified against official metadata before use:

- Supply side: credit standards, loan supply, backward-looking three months, weighted net percentage.
- Demand side: loan demand, backward-looking three months, weighted net percentage.
- Geography: euro area changing composition, code likely `U2`.
- Frequency: quarterly.
- Unit: percent.
- Aggregation method: euro area weighted net percentage, likely `WFNET`.

Candidate euro area series keys to verify first:

- `BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET` - credit standards for loans to enterprises, past three months.
- `BLS.Q.U2.ALL.Z.H.H.B3.ST.S.WFNET` - credit standards for housing loans to households, past three months.
- `BLS.Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET` - loan demand by enterprises, past three months.
- `BLS.Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET` - loan demand for housing loans to households, past three months.
- `BLS.Q.U2.ALL.Z.H.C.B3.ST.S.WFNET` - optional consumer credit standards, past three months.
- `BLS.Q.U2.ALL.Z.H.C.B3.ZZ.D.WFNET` - optional consumer credit demand, past three months.

Expected or forward-looking series (`F3`) should stay out of the first hero artifact unless the Data Proof confirms that the horizon and labeling are clear enough for a simple visual.

## First Sample Retrieval Objective

Load one supply series and one demand series from the official ECB API, preferably:

- Enterprise credit standards: `BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET`.
- Enterprise loan demand: `BLS.Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET`.

The first retrieval should save only a tiny raw CSV sample and a minimal normalized CSV if access and fields are clear. No charting pipeline should be built before this succeeds.

## Checks

- Can official ECB/BLS data be accessed from the Data Portal or Data API?
- Can a sample series be loaded as CSV without manual copying?
- Are time, geography, sector, item, horizon, market role, aggregation method, unit, and observation value fields understandable?
- Are supply and demand indicators comparable enough for a side-by-side lens?
- Is sign interpretation clear?
- Does the sample support a visible artifact, not just a table?
- Are missing values, revisions, or metadata quirks small enough for a compact proof?

## Stop Conditions

- Official ECB access fails or requires a non-reproducible manual path.
- The candidate series keys do not resolve or map to a different concept than expected.
- The sign convention cannot be clearly explained from official ECB documentation.
- Supply and demand values are not comparable enough for a side-by-side visual.
- The available sample would require unsupported claims, forecasts, rankings, or stress-score language.
- The proof starts expanding into a large pipeline before the minimal retrieval and metadata checks are complete.
