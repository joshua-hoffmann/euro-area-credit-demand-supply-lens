from __future__ import annotations

import csv
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


EXPECTED_CWD = Path(r"C:\Users\joshu\AI_WORKSPACE\projects\euro_area_credit_demand_supply_lens")
API_BASE = "https://data-api.ecb.europa.eu/service/data/BLS"

CORE_SERIES = [
    {
        "series_key": "BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET",
        "raw_file": "bls_enterprise_credit_standards_wfnet.csv",
        "fetch": False,
        "concept_label": "Credit standards for loans to enterprises",
        "segment": "enterprise",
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
        "raw_file": "bls_enterprise_loan_demand_wfnet.csv",
        "fetch": False,
        "concept_label": "Loan demand by enterprises",
        "segment": "enterprise",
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
    {
        "series_key": "BLS.Q.U2.ALL.Z.H.H.B3.ST.S.WFNET",
        "raw_file": "bls_housing_credit_standards_wfnet.csv",
        "fetch": True,
        "concept_label": "Credit standards for housing loans to households",
        "segment": "housing",
        "channel_candidate": "supply",
        "expected": {
            "FREQ": "Q",
            "REF_AREA": "U2",
            "BANK_SELECTION": "ALL",
            "BLS_ITEM": "Z",
            "BLS_COUNT": "H",
            "BLS_COUNT_DETAIL": "H",
            "TIME_HORIZON": "B3",
            "EFFECT_DOMAIN": "ST",
            "MARKET_ROLE": "S",
            "BLS_AGG_METHOD": "WFNET",
        },
    },
    {
        "series_key": "BLS.Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET",
        "raw_file": "bls_housing_loan_demand_wfnet.csv",
        "fetch": True,
        "concept_label": "Demand for housing loans to households",
        "segment": "housing",
        "channel_candidate": "demand",
        "expected": {
            "FREQ": "Q",
            "REF_AREA": "U2",
            "BANK_SELECTION": "ALL",
            "BLS_ITEM": "Z",
            "BLS_COUNT": "H",
            "BLS_COUNT_DETAIL": "H",
            "TIME_HORIZON": "B3",
            "EFFECT_DOMAIN": "ZZ",
            "MARKET_ROLE": "D",
            "BLS_AGG_METHOD": "WFNET",
        },
    },
]


def api_url(series_key: str) -> str:
    return f"{API_BASE}/{series_key.removeprefix('BLS.')}?format=csvdata"


def fetch_csv(series_key: str) -> bytes:
    request = Request(api_url(series_key), headers={"User-Agent": "codex-core4-proof/1.0"})
    with urlopen(request, timeout=45) as response:
        return response.read()


def read_rows(raw_path: Path) -> list[dict[str, str]]:
    with raw_path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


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


def sign_status(channel: str) -> str:
    if channel == "supply":
        return "resolved: positive credit standards = net tightening; negative = net easing"
    return "resolved: positive loan demand = net increase; negative = net decline"


def main() -> int:
    cwd = Path.cwd()
    if cwd != EXPECTED_CWD:
        raise SystemExit(f"Unexpected working directory: {cwd}")

    raw_dir = cwd / "data" / "raw"
    processed_dir = cwd / "data" / "processed"
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)

    normalized_rows: list[dict[str, str]] = []
    latest_rows: list[dict[str, str]] = []
    summary: list[dict[str, object]] = []

    for series in CORE_SERIES:
        series_key = series["series_key"]
        raw_path = raw_dir / series["raw_file"]
        route = api_url(series_key)

        if series["fetch"]:
            try:
                payload = fetch_csv(series_key)
            except (HTTPError, URLError, TimeoutError) as exc:
                raise SystemExit(f"Failed to retrieve {series_key} from {route}: {exc}") from exc
            raw_path.write_bytes(payload)
        elif not raw_path.exists():
            raise SystemExit(f"Required existing enterprise raw file not found: {raw_path}")

        rows = read_rows(raw_path)
        usable_rows = [row for row in rows if row.get("OBS_VALUE", "") != ""]
        if not usable_rows:
            raise SystemExit(f"No usable OBS_VALUE rows for {series_key}")

        first = usable_rows[0]
        latest = usable_rows[-1]
        metadata_match = metadata_status(first, series["expected"])
        interpretation = sign_status(series["channel_candidate"])

        for row in usable_rows:
            normalized_rows.append(
                {
                    "series_key": row.get("KEY") or series_key,
                    "concept_label": series["concept_label"],
                    "segment": series["segment"],
                    "channel_candidate": series["channel_candidate"],
                    "obs_period": row.get("TIME_PERIOD", ""),
                    "obs_value": row.get("OBS_VALUE", ""),
                    "unit_or_measure": unit_or_measure(row),
                    "metadata_match_status": metadata_match,
                    "sign_interpretation_status": interpretation,
                }
            )

        latest_rows.append(
            {
                "series_key": latest.get("KEY") or series_key,
                "concept_label": series["concept_label"],
                "segment": series["segment"],
                "channel_candidate": series["channel_candidate"],
                "latest_obs_period": latest.get("TIME_PERIOD", ""),
                "latest_obs_value": latest.get("OBS_VALUE", ""),
                "unit_or_measure": unit_or_measure(latest),
                "metadata_match_status": metadata_match,
                "sign_interpretation_status": interpretation,
            }
        )

        summary.append(
            {
                "series_key": series_key,
                "route": route if series["fetch"] else "reused existing local raw file from prior enterprise proof",
                "retrieval_succeeded": bool(series["fetch"]),
                "raw_file": str(raw_path),
                "observations": len(usable_rows),
                "first_observation_period": first.get("TIME_PERIOD", ""),
                "last_observation_period": latest.get("TIME_PERIOD", ""),
                "latest_observation_period": latest.get("TIME_PERIOD", ""),
                "latest_observation_value": latest.get("OBS_VALUE", ""),
                "columns": list(first.keys()),
                "available_metadata_fields": [
                    key for key in first.keys() if key not in {"OBS_VALUE", "TIME_PERIOD"}
                ],
                "metadata_match_status": metadata_match,
                "title": first.get("TITLE", ""),
                "title_compl": first.get("TITLE_COMPL", ""),
                "unit_or_measure": unit_or_measure(first),
            }
        )

    normalized_path = processed_dir / "bls_core4_data_proof_sample.csv"
    normalized_fields = [
        "series_key",
        "concept_label",
        "segment",
        "channel_candidate",
        "obs_period",
        "obs_value",
        "unit_or_measure",
        "metadata_match_status",
        "sign_interpretation_status",
    ]
    with normalized_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=normalized_fields)
        writer.writeheader()
        writer.writerows(normalized_rows)

    latest_path = processed_dir / "bls_core4_latest_values.csv"
    latest_fields = [
        "series_key",
        "concept_label",
        "segment",
        "channel_candidate",
        "latest_obs_period",
        "latest_obs_value",
        "unit_or_measure",
        "metadata_match_status",
        "sign_interpretation_status",
    ]
    with latest_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=latest_fields)
        writer.writeheader()
        writer.writerows(latest_rows)

    print(
        json.dumps(
            {
                "normalized_file": str(normalized_path),
                "latest_values_file": str(latest_path),
                "summary": summary,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
