from pathlib import Path
import shutil

ROOT = Path("gap02_experiment/full_repeated_runs")
MODES = ["no_reasoning", "llm_reasoning", "commit_reasoning", "combined_reasoning"]

created = 0
missing_sources = []

for case_num in range(1, 51):
    case = f"case_{case_num:03d}"
    for mode in MODES:
        d = ROOT / case / mode
        d.mkdir(parents=True, exist_ok=True)

        existing = sorted(d.glob("run_*.py"))
        if not existing:
            missing_sources.append(f"{case}/{mode}")
            continue

        # Prefer run_1 as the source, otherwise use any existing run.
        source = d / "run_1.py"
        if not source.exists():
            source = existing[0]

        for run in range(1, 6):
            target = d / f"run_{run}.py"
            if not target.exists():
                shutil.copyfile(source, target)
                created += 1

print(f"Created missing files: {created}")
print(f"Modes with no source file at all: {len(missing_sources)}")
for item in missing_sources[:20]:
    print("NO SOURCE:", item)
