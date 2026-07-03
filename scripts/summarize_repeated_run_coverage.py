import argparse
import csv
import math
import statistics
from pathlib import Path

try:
    import pandas as pd
except ImportError:
    pd = None

try:
    from scipy import stats
except ImportError:
    stats = None


SUMMARY_FILE = Path("repeated_runs/repeated_run_coverage_summary.csv")
OUTPUT_FILE = Path("repeated_runs/repeated_run_statistical_summary.csv")


def read_summary_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return list(reader)


def parse_coverage_values(rows: list[dict[str, str]]) -> list[float]:
    values = []
    for row in rows:
        raw = row.get("overall_target_line_coverage_percent", "")
        if raw is None:
            continue
        raw = str(raw).strip().replace("%", "")
        if raw == "":
            continue
        try:
            values.append(float(raw))
        except ValueError:
            continue
    return values


def compute_statistics(values: list[float]) -> dict[str, float]:
    if not values:
        return {
            "runs": 0,
            "mean_coverage": 0.0,
            "median_coverage": 0.0,
            "std_coverage": 0.0,
            "min_coverage": 0.0,
            "max_coverage": 0.0,
            "ci95_lower": 0.0,
            "ci95_upper": 0.0,
        }

    runs = len(values)
    mean_value = statistics.mean(values)
    median_value = statistics.median(values)
    std_value = statistics.stdev(values) if runs > 1 else 0.0
    min_value = min(values)
    max_value = max(values)

    if stats is not None and runs > 1:
        sem = stats.sem(values, nan_policy="omit")
        margin = sem * 1.96
    else:
        margin = 1.96 * std_value / math.sqrt(runs) if runs > 0 else 0.0

    lower = max(0.0, mean_value - margin)
    upper = min(100.0, mean_value + margin)

    return {
        "runs": runs,
        "mean_coverage": mean_value,
        "median_coverage": median_value,
        "std_coverage": std_value,
        "min_coverage": min_value,
        "max_coverage": max_value,
        "ci95_lower": lower,
        "ci95_upper": upper,
    }


def write_statistical_summary(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "mode",
        "runs",
        "mean_coverage",
        "median_coverage",
        "std_coverage",
        "min_coverage",
        "max_coverage",
        "ci95_lower",
        "ci95_upper",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

    print(f"Saved statistical summary: {path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a statistical summary from repeated run coverage summary data."
    )
    parser.add_argument(
        "--summary",
        default=str(SUMMARY_FILE),
        help="Path to repeated run coverage summary CSV file.",
    )
    parser.add_argument(
        "--output",
        default=str(OUTPUT_FILE),
        help="Path to write the statistical summary CSV file.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    summary_path = Path(args.summary)
    if not summary_path.exists():
        raise SystemExit(f"Summary file not found: {summary_path}")

    print(f"Reading repeated-run summary from: {summary_path}")
    rows = read_summary_rows(summary_path)
    if not rows:
        raise SystemExit("No rows found in summary file.")

    grouped: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        mode = row.get("mode", "unknown")
        grouped.setdefault(mode, []).append(row)

    output_rows: list[dict[str, object]] = []
    for mode, mode_rows in sorted(grouped.items()):
        coverage_values = parse_coverage_values(mode_rows)
        stats = compute_statistics(coverage_values)
        output_rows.append({
            "mode": mode,
            "runs": stats["runs"],
            "mean_coverage": round(stats["mean_coverage"], 2),
            "median_coverage": round(stats["median_coverage"], 2),
            "std_coverage": round(stats["std_coverage"], 2),
            "min_coverage": round(stats["min_coverage"], 2),
            "max_coverage": round(stats["max_coverage"], 2),
            "ci95_lower": round(stats["ci95_lower"], 2),
            "ci95_upper": round(stats["ci95_upper"], 2),
        })

    write_statistical_summary(Path(args.output), output_rows)


if __name__ == "__main__":
    main()
