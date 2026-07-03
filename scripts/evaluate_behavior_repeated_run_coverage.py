import argparse
import csv
import json
import os
import re
import subprocess
import sys
import traceback
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

try:
    import coverage
except ImportError:
    coverage = None

try:
    import trace
except ImportError:
    trace = None

DEFAULT_MODES = [
    "no_reasoning",
    "llm_reasoning",
    "commit_reasoning",
    "combined_reasoning",
]

ROOT = Path(".")
META_PATH = ROOT / "gap02_experiment" / "selected_data" / "testeval_behavior_50" / "metadata.json"
REPEATED_ROOT = ROOT / "repeated_runs"
DETAIL_CSV = REPEATED_ROOT / "repeated_run_coverage_detail.csv"
SUMMARY_CSV = REPEATED_ROOT / "repeated_run_coverage_summary.csv"

RUN_DIR_PATTERN = re.compile(r"run_(\d+)")
TEST_FILE_PATTERN = re.compile(r"test_[^_]+_(\d{3})\.py$")


def load_metadata() -> dict[str, dict]:
    if not META_PATH.exists():
        raise FileNotFoundError(f"metadata.json not found at {META_PATH}")

    with META_PATH.open("r", encoding="utf-8") as handle:
        metadata = json.load(handle)

    return {item["id"]: item for item in metadata}


def list_run_dirs(root: Path) -> list[Path]:
    return sorted(p for p in root.iterdir() if p.is_dir() and RUN_DIR_PATTERN.match(p.name))


def parse_run_number(run_dir: Path) -> int | None:
    match = RUN_DIR_PATTERN.match(run_dir.name)
    return int(match.group(1)) if match else None


def parse_example_id(test_file: Path) -> int | None:
    match = TEST_FILE_PATTERN.match(test_file.name)
    return int(match.group(1)) if match else None


def run_pytest_with_coverage(test_file: Path, source_file: Path) -> tuple[bool, set[int], str]:
    """Run pytest with coverage.py and return executed line numbers for the source file."""
    coverage_output = ""
    executed_lines: set[int] = set()
    passed = False

    if coverage is not None:
        try:
            subprocess.run(
                [sys.executable, "-m", "coverage", "erase"],
                capture_output=True,
                text=True,
                check=False,
            )

            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "coverage",
                    "run",
                    "-m",
                    "pytest",
                    str(test_file),
                    "-q",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            coverage_output = result.stdout + result.stderr
            passed = result.returncode == 0

            cov = coverage.Coverage(data_file=".coverage")
            cov.load()
            data = cov.get_data()
            executed_lines = set(data.lines(str(source_file.resolve())) or data.lines(str(source_file)) or [])
            return passed, executed_lines, coverage_output
        except Exception as exc:  # pragma: no cover
            print(f"Coverage.py execution failed for {test_file}: {exc}")
            print(traceback.format_exc())

    return run_pytest_with_trace(test_file, source_file)


def run_pytest_with_trace(test_file: Path, source_file: Path) -> tuple[bool, set[int], str]:
    """Fallback coverage measurement using trace.py."""
    if trace is None:
        raise RuntimeError("Neither coverage.py nor trace.py is available.")

    executed_lines: set[int] = set()
    passed = False
    output_buffer = StringIO()
    old_argv = sys.argv[:]

    try:
        tracer = trace.Trace(count=True, trace=False)
        sys.argv = ["pytest", str(test_file), "-q"]

        with redirect_stdout(output_buffer), redirect_stderr(output_buffer):
            try:
                result = tracer.runctx(
                    "import pytest; pytest.main([test_file, '-q'])",
                    {"pytest": __import__("pytest"), "test_file": str(test_file)},
                    {},
                )
                passed = result == 0
            except SystemExit as exc:
                passed = exc.code == 0
            except Exception:
                passed = False

        results = tracer.results()
        counts = results.counts
        source_file_resolved = str(source_file.resolve())

        for (filename, lineno), count in counts.items():
            try:
                if str(Path(filename).resolve()) == source_file_resolved:
                    executed_lines.add(lineno)
            except OSError:
                continue

        return passed, executed_lines, output_buffer.getvalue()
    finally:
        sys.argv = old_argv


def evaluate_test_file(
    run_number: int,
    mode: str,
    test_file: Path,
    metadata_map: dict[int, dict],
) -> dict[str, object]:
    example_id = parse_example_id(test_file)
    source_file = None
    target_lines = []

    if example_id is not None and example_id in metadata_map:
        item = metadata_map[example_id]
        source_file = Path(item["selected_file"])
        target_lines = list(item.get("target_lines", []))
    else:
        source_file = Path("UNKNOWN")

    source_path = str(source_file)
    if source_file != Path("UNKNOWN") and not source_file.exists():
        source_file = ROOT / source_file

    try:
        passed, executed_lines, _ = run_pytest_with_coverage(test_file, source_file)
    except Exception as exc:
        print(f"ERROR evaluating {test_file}: {exc}")
        print(traceback.format_exc())
        passed = False
        executed_lines = set()

    covered = len([line for line in target_lines if line in executed_lines])
    total = len(target_lines)
    coverage_percent = round((covered / total) * 100, 2) if total else 0.0

    return {
        "run": run_number,
        "mode": mode,
        "example_id": f"{example_id:03d}" if example_id is not None else "unknown",
        "test_file": str(test_file),
        "source_file": source_path,
        "pytest_passed": passed,
        "total_target_lines": total,
        "covered_target_lines": covered,
        "target_line_coverage_percent": coverage_percent,
    }


def collect_test_files(root: Path) -> list[tuple[int, str, Path]]:
    rows: list[tuple[int, str, Path]] = []
    for run_dir in list_run_dirs(root):
        run_number = parse_run_number(run_dir)
        if run_number is None:
            continue

        for mode in DEFAULT_MODES:
            mode_dir = run_dir / mode
            if not mode_dir.exists():
                print(f"Skipping missing mode directory: {mode_dir}")
                continue

            py_files = sorted(mode_dir.glob("*.py"))
            for test_file in py_files:
                rows.append((run_number, mode, test_file))

    return rows


def save_csv(path: Path, rows: list[dict[str, object]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def summarize_details(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    summary = {}
    for row in rows:
        key = (row["run"], row["mode"])
        if key not in summary:
            summary[key] = {
                "run": row["run"],
                "mode": row["mode"],
                "files": 0,
                "passed_files": 0,
                "total_target_lines": 0,
                "covered_target_lines": 0,
            }

        data = summary[key]
        data["files"] += 1
        data["passed_files"] += int(row["pytest_passed"])
        data["total_target_lines"] += row["total_target_lines"]
        data["covered_target_lines"] += row["covered_target_lines"]

    summary_rows = []
    for data in sorted(summary.values(), key=lambda item: (item["run"], item["mode"])):
        total = data["total_target_lines"]
        covered = data["covered_target_lines"]
        data["overall_target_line_coverage_percent"] = round(
            (covered / total) * 100, 2
        ) if total else 0.0
        summary_rows.append(data)

    return summary_rows


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evaluate target-line coverage for repeated run outputs."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Project root directory to run from (default: current working directory).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    os.chdir(args.root)

    print("Loading metadata...")
    metadata_map = load_metadata()

    print(f"Collecting repeated run test files from {REPEATED_ROOT}")
    test_entries = collect_test_files(REPEATED_ROOT)
    if not test_entries:
        print("No repeated-run test files found. Exiting.")
        return

    detail_rows = []
    for run_number, mode, test_file in test_entries:
        print(f"Evaluating run={run_number} mode={mode} test={test_file.name}")
        try:
            row = evaluate_test_file(run_number, mode, test_file, metadata_map)
            detail_rows.append(row)
        except Exception as exc:
            print(f"Failed to evaluate {test_file}: {exc}")
            print(traceback.format_exc())

    if not detail_rows:
        print("No coverage measurements were produced.")
        return

    detail_fields = [
        "run",
        "mode",
        "example_id",
        "test_file",
        "source_file",
        "pytest_passed",
        "total_target_lines",
        "covered_target_lines",
        "target_line_coverage_percent",
    ]
    save_csv(DETAIL_CSV, detail_rows, detail_fields)
    print(f"Saved detail coverage file: {DETAIL_CSV}")

    summary_rows = summarize_details(detail_rows)
    summary_fields = [
        "run",
        "mode",
        "files",
        "passed_files",
        "total_target_lines",
        "covered_target_lines",
        "overall_target_line_coverage_percent",
    ]
    save_csv(SUMMARY_CSV, summary_rows, summary_fields)
    print(f"Saved summary coverage file: {SUMMARY_CSV}")

    print("Evaluation complete.")


if __name__ == "__main__":
    main()
