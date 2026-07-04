from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec


EXPECTED_CWD = Path(r"C:\Users\joshu\AI_WORKSPACE\projects\euro_area_credit_demand_supply_lens")
INPUT_PATH = Path("data/processed/bls_core4_lens_chart_data.csv")
OUTPUT_CSV = Path("data/processed/euro_area_bls_core4_demand_supply_lens.csv")
OUTPUT_PNG = Path("artifacts/euro_area_bls_core4_demand_supply_lens.png")

TITLE = "Euro Area BLS Core-4 Demand-Supply Lens"
SUBTITLE = (
    "Quarterly weighted net percentages, 2003 Q1 to 2026 Q2. "
    "Survey balances only; not hard lending quantities."
)
LATEST_SUMMARY = (
    "2026 Q2: standards remain on the tightening side; "
    "demand is uneven and close to flat."
)
FOOTER = (
    "Source: ECB Bank Lending Survey via ECB Data API. Positive standards = tighter; "
    "positive demand = stronger. Survey balances, not realized lending volumes."
)

SERIES_ORDER = [
    "BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET",
    "BLS.Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET",
    "BLS.Q.U2.ALL.Z.H.H.B3.ST.S.WFNET",
    "BLS.Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET",
]

DISPLAY = {
    "BLS.Q.U2.ALL.O.E.Z.B3.ST.S.WFNET": {
        "label": "Enterprise credit standards",
        "sub_label": "Supply: >0 tighter standards | <0 easier standards",
        "positive": "net tightening",
        "negative": "net easing",
        "near_zero": "broadly unchanged",
        "color": "#A65F00",
        "card_bg": "#FFF7E8",
    },
    "BLS.Q.U2.ALL.O.E.Z.B3.ZZ.D.WFNET": {
        "label": "Enterprise loan demand",
        "sub_label": "Demand: >0 stronger demand | <0 weaker demand",
        "positive": "net increase in demand",
        "negative": "net decline in demand",
        "near_zero": "broadly unchanged",
        "color": "#246A9C",
        "card_bg": "#EAF4FB",
    },
    "BLS.Q.U2.ALL.Z.H.H.B3.ST.S.WFNET": {
        "label": "Housing credit standards",
        "sub_label": "Supply: >0 tighter standards | <0 easier standards",
        "positive": "net tightening",
        "negative": "net easing",
        "near_zero": "broadly unchanged",
        "color": "#A65F00",
        "card_bg": "#FFF7E8",
    },
    "BLS.Q.U2.ALL.Z.H.H.B3.ZZ.D.WFNET": {
        "label": "Housing loan demand",
        "sub_label": "Demand: >0 stronger demand | <0 weaker demand",
        "positive": "net increase in demand",
        "negative": "net decline in demand",
        "near_zero": "broadly unchanged",
        "color": "#246A9C",
        "card_bg": "#EAF4FB",
    },
}


def quarter_sort_key(period: str) -> tuple[int, int]:
    year_text, quarter_text = period.split("-Q")
    return int(year_text), int(quarter_text)


def display_period(period: str) -> str:
    year, quarter = quarter_sort_key(period)
    return f"{year} Q{quarter}"


def load_rows() -> list[dict[str, str]]:
    if not INPUT_PATH.exists():
        raise SystemExit(f"Missing input CSV: {INPUT_PATH}")
    with INPUT_PATH.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise SystemExit(f"Input CSV is empty: {INPUT_PATH}")
    return rows


def group_and_validate(rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row["series_key"]].append(row)

    if set(grouped) != set(SERIES_ORDER):
        raise SystemExit(f"Expected exactly four proven Core-4 series, found: {sorted(grouped)}")

    counts = set()
    latest_periods = set()
    first_periods = set()
    for series_key in SERIES_ORDER:
        series_rows = grouped[series_key]
        series_rows.sort(key=lambda row: quarter_sort_key(row["obs_period"]))
        counts.add(len(series_rows))
        first_periods.add(series_rows[0]["obs_period"])
        latest_periods.add(series_rows[-1]["obs_period"])
        for row in series_rows:
            if row.get("obs_value", "") == "":
                raise SystemExit(f"Missing obs_value in {series_key}")

    if len(counts) != 1:
        raise SystemExit(f"Observation counts differ across series: {sorted(counts)}")
    if len(latest_periods) != 1:
        raise SystemExit(f"Latest periods are not aligned: {sorted(latest_periods)}")
    if len(first_periods) != 1:
        raise SystemExit(f"First periods are not aligned: {sorted(first_periods)}")

    return grouped


def latest_interpretation(series_key: str, value: float) -> str:
    display = DISPLAY[series_key]
    if -1.0 <= value <= 1.0:
        return display["near_zero"]
    if value > 0:
        return display["positive"]
    return display["negative"]


def write_supporting_csv(grouped: dict[str, list[dict[str, str]]]) -> None:
    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "series_key",
        "concept_label",
        "display_label",
        "segment",
        "channel_candidate",
        "obs_period",
        "obs_value",
        "unit_or_measure",
        "positive_direction",
        "negative_direction",
        "zero_reference",
        "broadly_unchanged_band_min",
        "broadly_unchanged_band_max",
        "latest_obs_period",
        "latest_obs_value",
        "latest_interpretation",
        "artifact_title",
        "source_note",
    ]

    output_rows: list[dict[str, str]] = []
    for series_key in SERIES_ORDER:
        series_rows = grouped[series_key]
        latest = series_rows[-1]
        latest_value = float(latest["obs_value"])
        display = DISPLAY[series_key]
        for row in series_rows:
            output_rows.append(
                {
                    "series_key": series_key,
                    "concept_label": row["concept_label"],
                    "display_label": display["label"],
                    "segment": row["segment"],
                    "channel_candidate": row["channel_candidate"],
                    "obs_period": row["obs_period"],
                    "obs_value": row["obs_value"],
                    "unit_or_measure": row["unit_or_measure"],
                    "positive_direction": display["positive"],
                    "negative_direction": display["negative"],
                    "zero_reference": "0",
                    "broadly_unchanged_band_min": "-1",
                    "broadly_unchanged_band_max": "1",
                    "latest_obs_period": latest["obs_period"],
                    "latest_obs_value": latest["obs_value"],
                    "latest_interpretation": latest_interpretation(series_key, latest_value),
                    "artifact_title": TITLE,
                    "source_note": FOOTER,
                }
            )

    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output_rows)


def make_hero_png(grouped: dict[str, list[dict[str, str]]]) -> None:
    periods = [row["obs_period"] for row in grouped[SERIES_ORDER[0]]]
    x_values = list(range(len(periods)))
    year_ticks = [
        idx
        for idx, period in enumerate(periods)
        if period.endswith("-Q1") and int(period[:4]) % 4 == 0
    ]
    year_labels = [periods[idx][:4] for idx in year_ticks]

    all_values = [
        float(row["obs_value"])
        for series_key in SERIES_ORDER
        for row in grouped[series_key]
    ]
    y_abs = max(abs(min(all_values)), abs(max(all_values)), 20)
    y_limit = (int(y_abs / 10) + 1) * 10

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.unicode_minus": False,
        }
    )

    fig = plt.figure(figsize=(15.5, 10.8), dpi=170)
    fig.patch.set_facecolor("#F6F4EF")
    grid = GridSpec(
        4,
        2,
        figure=fig,
        width_ratios=[7.7, 1.9],
        height_ratios=[1, 1, 1, 1],
        hspace=0.48,
        wspace=0.05,
        left=0.075,
        right=0.94,
        top=0.84,
        bottom=0.105,
    )

    fig.text(0.075, 0.955, TITLE, ha="left", va="top", fontsize=23, fontweight="bold", color="#1F2933")
    fig.text(0.075, 0.918, SUBTITLE, ha="left", va="top", fontsize=11.8, color="#52606D")
    fig.text(
        0.075,
        0.883,
        LATEST_SUMMARY,
        ha="left",
        va="top",
        fontsize=11.2,
        color="#243B53",
        bbox={
            "boxstyle": "round,pad=0.35,rounding_size=0.08",
            "facecolor": "#E6EFF6",
            "edgecolor": "#B7D0E4",
            "linewidth": 0.7,
        },
    )

    for row_index, series_key in enumerate(SERIES_ORDER):
        display = DISPLAY[series_key]
        series_rows = grouped[series_key]
        values = [float(row["obs_value"]) for row in series_rows]
        latest = series_rows[-1]
        latest_value = float(latest["obs_value"])
        latest_label = latest_interpretation(series_key, latest_value)

        axis = fig.add_subplot(grid[row_index, 0])
        axis.set_facecolor("#FFFFFF")
        axis.axhspan(-1, 1, color="#DFEBD7", alpha=0.55, linewidth=0)
        axis.axhline(0, color="#36454F", linewidth=1.0, alpha=0.75)
        axis.plot(x_values, values, color=display["color"], linewidth=2.05)
        axis.scatter(
            [x_values[-1]],
            [latest_value],
            s=68,
            color=display["color"],
            edgecolor="#FFFFFF",
            linewidth=1.5,
            zorder=4,
        )
        axis.set_ylim(-y_limit, y_limit)
        axis.set_xlim(0, len(periods) - 1)
        axis.set_title(display["label"], loc="left", pad=8, fontsize=12.5, fontweight="bold", color="#1F2933")
        axis.text(
            0,
            0.86,
            display["sub_label"],
            transform=axis.transAxes,
            ha="left",
            va="top",
            fontsize=9.4,
            color="#52606D",
        )
        axis.grid(axis="y", color="#D9E2EC", linewidth=0.75, alpha=0.8)
        axis.spines["top"].set_visible(False)
        axis.spines["right"].set_visible(False)
        axis.spines["left"].set_color("#BCCCDC")
        axis.spines["bottom"].set_color("#BCCCDC")
        axis.tick_params(axis="y", colors="#52606D", labelsize=9)

        if row_index == len(SERIES_ORDER) - 1:
            axis.set_xticks(year_ticks)
            axis.set_xticklabels(year_labels, color="#52606D", fontsize=9)
            axis.set_xlabel("Observation period", color="#1F2933", labelpad=7)
        else:
            axis.set_xticks(year_ticks)
            axis.tick_params(axis="x", labelbottom=False)

        if row_index == 1:
            axis.set_ylabel("Weighted net percentage", color="#1F2933", labelpad=12)

        card_axis = fig.add_subplot(grid[row_index, 1])
        card_axis.set_facecolor(display["card_bg"])
        for spine in card_axis.spines.values():
            spine.set_edgecolor("#CBD5E1")
            spine.set_linewidth(0.8)
        card_axis.set_xticks([])
        card_axis.set_yticks([])
        card_axis.text(0.08, 0.78, display_period(latest["obs_period"]), fontsize=9.5, color="#52606D", ha="left")
        card_axis.text(
            0.08,
            0.48,
            f"{latest_value:+.1f}",
            fontsize=22,
            fontweight="bold",
            color=display["color"],
            ha="left",
        )
        card_axis.text(0.08, 0.22, latest_label, fontsize=9.5, color="#1F2933", ha="left", wrap=True)

    fig.text(0.075, 0.045, FOOTER, ha="left", va="bottom", fontsize=9.4, color="#52606D")

    OUTPUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT_PNG, facecolor=fig.get_facecolor())
    plt.close(fig)


def main() -> int:
    cwd = Path.cwd()
    if cwd != EXPECTED_CWD:
        raise SystemExit(f"Unexpected working directory: {cwd}")

    rows = load_rows()
    grouped = group_and_validate(rows)
    write_supporting_csv(grouped)
    make_hero_png(grouped)

    first_period = grouped[SERIES_ORDER[0]][0]["obs_period"]
    latest_period = grouped[SERIES_ORDER[0]][-1]["obs_period"]
    print(f"Loaded rows: {len(rows)}")
    print(f"Columns: {len(rows[0])}")
    print(f"Series count: {len(grouped)}")
    print(f"Observations per series: {len(grouped[SERIES_ORDER[0]])}")
    print(f"First observation period: {first_period}")
    print(f"Last observation period: {latest_period}")
    print(f"Supporting CSV: {OUTPUT_CSV}")
    print(f"Hero PNG: {OUTPUT_PNG}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
