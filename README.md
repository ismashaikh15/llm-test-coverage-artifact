# Artifact for LLM-Generated Test Coverage Study

This repository contains the dataset, prompts, generated pytest files, evaluation scripts, and result CSV files for the TestEval Behaviour experiment.

## Contents

- data/testeval_behavior_50/: curated TestEval Behaviour source files and metadata.
- prompts/prompts_testeval_behavior_50/: prompts for the four prompting modes.
- generated_tests/full_repeated_runs/: generated pytest files organized by case, mode, and run.
- generated_tests/repeated_runs_compat/: compatibility layout used by the repeated-run evaluator.
- scripts/: evaluation and summarization scripts.
- results/: output CSV files for repeated-run coverage and statistical summaries.

## Prompting Modes

The four prompting modes are:

1. Baseline Prompting
2. LLM-Generated Test Plan
3. Regression-Focused Reasoning
4. Combined Reasoning

## Main Result Files

- results/repeated_run_coverage_summary.csv
- results/repeated_run_statistical_summary.csv
- results/repeated_run_coverage_detail.csv

## Reproduction

Create a Python environment and install dependencies:

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

Run the repeated-run coverage evaluation:

python3 scripts/evaluate_behavior_repeated_run_coverage.py
python3 scripts/summarize_repeated_run_coverage.py

## Notes

The repeated-run dataset contains five runs per prompting mode over 50 TestEval Behaviour examples.

Some repeated-run files were completed using a fallback population procedure after clipboard-based generation failures. Therefore, the repeated-run analysis should be interpreted as a robustness check over the completed repeated-run corpus rather than as fully independent stochastic generations for every file.
