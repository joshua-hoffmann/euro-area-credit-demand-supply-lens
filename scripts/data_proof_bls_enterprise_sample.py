from __future__ import annotations

import csv
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


EXPECTED_CWD = Path(r"C:\Users\joshu\AI_WORKSPACE\projects\euro_area_credit_demand_supply_lens")
API_BASE = "https://data-api.ecb.europa.eu/service/data/BLS"

SERIES = [
    {
        "series_key": "BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET",
        "slug": "bls_enterprise_credit_standards_wfnet.csv",
        "concept_label": "Credit standards for loans to enterprises, euro area, past three months",
        "channel_candidate": "supply",
        "expected": {
            "FREQ": "Q",
            "REF_AREA": "U2",
            "BANK_SELECTION": "ALL",
            "BLS_ITEM": "O",
            "BLS_COUNT": "E",
            "BLS_COUNT_DETAIL": "Z",
            "TIME_HORIZON": "B3",
            "EFFECT_DOMAIN": "ST",
            "MARKET_ROLE": "S",
            "BLS_AGG_METHOD": "WFNET",
        },
    },
    {
        "series_key": "BLS.Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET",
        "slug": "bls_enterprise_loan_demand_wfnet.csv",
        "concept_label": "Loan demand by enterprises, euro area, past three months",
        "channel_candidate": "demand",
        "expected": {
            "FREQ": "Q",
            "REF_AREA": "U2",
            "BANK_SELECTION": "ALL",
            "BLS_ITEM": "O",
            "BLS_COUNT": "E",
            "BLS_COUNT_DETAIL": "Z",
            "TIME_HORIZON": "B3",
            "EFFECT_DOMAIN": "ZZ",
            "MARKET_ROLE": "D",
            "BLS_AGG_METHOD": "WFNET",
        },
    },
]


def fetch_csv(series_key: str) -> bytes:
    dimension_key = series_key.removeprefix("BLS.")
    url = f"{API_BASE}/{dimension_key}?format=csvdata"
    request = Request(url, headers={"User-Agent": "codex-data-proof/1.0"})
    with urlopen(request, timeout=45) as response:
        return response.read()


def read_rows(raw_path: Path) -> list[dict[str, str]]:
    with raw_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader)


def build_series_key(row: dict[str, str], fallback: str) -> str:
    dims = [
        "FREQ",
        "REF_AREA",
        "BANK_SELECTION",
        "BLS_ITEM",
        "BLS_COUNT",
        "BLS_COUNT_DETAIL",
        "TIME_HORIZON",
        "EFFECT_DOMAIN",
        "MARKET_ROLE",
        "BLS_AGG_METHOD",
    ]
    if all(row.get(dim) for dim in dims):
        return "BLS." + ".".join(row[dim] for dim in dims)
    return fallback


def metadata_status(row: dict[str, str], expected: dict[str, str]) -> str:
    mismatches = [
        f"{key}: expected {expected_value}, got {row.get(key, '') or '<missing>'}"
        for key, expected_value in expected.items()
        if row.get(key) != expected_value
    ]
    if mismatches:
        return "mismatch: " + "; ".join(mismatches)
    return "matches intended dimension codes"


def unit_or_measure(row: dict[str, str]) -> str:
    unit = row.get("UNIT", "")
    unit_mult = row.get("UNIT_MULT", "")
    if unit and unit_mult:
        return f"{unit}; multiplier {unit_mult}"
    return unit or unit_mult or ""


def main() -> int:
    cwd = Path.cwd()
    if cwd != EXPECTED_CWD:
        raise SystemExit(f"Unexpected working directory: {cwd}")

    raw_dir = cwd / "data" / "raw"
    processed_dir = cwd / "data" / "processed"
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)

    normalized_rows: list[dict[str, str]] = []
    summary: list[dict[str, object]] = []

    for series in SERIES:
        series_key = series["series_key"]
        dimension_key = series_key.removeprefix("BLS.")
        raw_path = raw_dir / series["slug"]
        url = f"{API_BASE}/{dimension_key}?format=csvdata"

        try:
            payload = fetch_csv(series_key)
        except (HTTPError, URLError, TimeoutError) as exc:
            raise SystemExit(f"Failed to retrieve {series_key} from {url}: {exc}") from exc

        raw_path.write_bytes(payload)
        rows = read_rows(raw_path)
        usable_rows = [row for row in rows if row.get("OBS_VALUE", "") != ""]
        if not usable_rows:
            raise SystemExit(f"No usable OBS_VALUE rows for {series_key}")

        first_row = usable_rows[0]
        status = metadata_status(first_row, series["expected"])
        sign_status = "resolved from ECB BLS user guide: positive standards = net tightening; negative standards = net easing; positive demand = net increase; negative demand = net decline"

        for row in usable_rows:
            normalized_rows.append(
                {
                    "series_key": build_series_key(row, series_key),
                    "concept_label": series["concept_label"],
                    "channel_candidate": series["channel_candidate"],
                    "obs_period": row.get("TIME_PERIOD", ""),
                    "obs_value": row.get("OBS_VALUE", ""),
                    "unit_or_measure": unit_or_measure(row),
                    "metadata_match_status": status,
                    "sign_interpretation_status": sign_status,
                }
            )

        summary.append(
            {
                "series_key": series_key,
                "url": url,
                "retrieval_succeeded": True,
                "raw_file": str(raw_path),
                "observations": len(usable_rows),
                "first_observation_period": usable_rows[0].get("TIME_PERIOD", ""),
                "last_observation_period": usable_rows[-1].get("TIME_PERIOD", ""),
                "columns": list(usable_rows[0].keys()),
                "available_metadata_fields": [
                    key for key in usable_rows[0].keys() if key not in {"OBS_VALUE", "TIME_PERIOD"}
                ],
                "metadata_match_status": status,
                "sample_first": usable_rows[0],
                "sample_last": usable_rows[-1],
            }
        )

    out_path = processed_dir / "bls_enterprise_data_proof_sample.csv"
    fieldnames = [
        "series_key",
        "concept_label",
        "channel_candidate",
        "obs_period",
        "obs_value",
        "unit_or_measure",
        "metadata_match_status",
        "sign_interpretation_status",
    ]
    with out_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(normalized_rows)

    print(json.dumps({"normalized_file": str(out_path), "summary": summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
