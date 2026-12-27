# Changelog

The version number belongs to the benchmark, not only to the code. Results are comparable within a major version: a
change to the outcome bank, to the pools of runs, to the thresholds for harm, to the grader or to the definition of a
score raises the major version, and all result files are regenerated. New gates, new analyses and corrections of the
documents raise the minor or the patch version. Corrections of the data are also listed in `data/DATA_CARD.md`.

## 1.0.0

The version of the paper "ReplayGate: A Benchmark for Reliable Multilingual LLM Release Decisions". It is the first
version of the benchmark.

- **Benchmark.** The package `replaygate.benchmark`: the interface for gates, 13 reference gates, four tracks (decisions
  on transitions and unchanged pairs, traffic mixes, error levels, sequences), scores with intervals, and the command
  `python -m replaygate benchmark`.
- **Data.** Two more outcome banks (`bank_ours_fresh.npz`, `bank_sequential.npz`), the open tables in `data/tables/`, the
  certified labels in `data/benchmark/`, and the data card.
- **Leaderboard.** `LEADERBOARD.md` and `reproduction/leaderboard.py`. The first submitted gate is the gate of the case
  study, `examples/replay_check.py`, with its run in `results/gates/replay_check/`.
- **Analyses.** Other thresholds, costs and traffic, the stricter validity check, the information per paired run, the case
  study with hold-outs by dataset, by deployed model and by model family, later runs and the strict grader
  (`experiments/benchmark/`).
- **Audit of the grader.** A blinded audit of 1,000 responses by two language-model judges, with a protocol that was
  frozen before the judges ran (`data/grading_audit/v2/`). The data card lists the known defects of the grader. No
  outcome changed.
- **Reproduction.** `bash reproduction/run_all.sh` regenerates every result, table, figure and number of the paper.
- **Terms.** The documents say *transition* for a change between two stored configurations and *reference runs* for the
  runs that score a decision. File, column and option names keep the words `release` and `truth`.

Known limits of this version are in the data card under "Keep in mind": the judges of the audit come from one provider,
no person checked the grades or the translations, the 19 configurations come from eight checkpoints, and the labels of
harm are estimates.

## 0.2.0

The study behind the benchmark, "Did the Old Bugs Come Back? What Failure-Derived Test Suites Measure in Multilingual
LLM Release Gating": the outcome banks of the five datasets, the analyses of the study and `scripts/reproduce_all.sh`
(`docs/STUDY.md`).
