# Changelog

The version number belongs to the benchmark, not only to the code. Results are comparable within a major version: a
change to the outcome bank, to the pools of runs, to the thresholds for harm, to the grader or to the definition of a
score raises the major version, and all result files are regenerated. New gates, new analyses and corrections of the
documents raise the minor or the patch version. Corrections of the data are also listed in `data/DATA_CARD.md`.

## 2.0.0

A correction of the grader. All outcome banks, labels and results are new, so scores of version 1 and of version 2 are not
comparable. The responses, the items, the transitions, the pools of runs and the 13 reference gates are the same.

- **Grader.** Parser v3.0 reads the last answer that a response states. Parser v2.2 took the first marked answer, also when
  the response went on, worked the problem out and arrived at another one. After 4-bit quantization, two models do this
  often in Chinese or Swahili, so version 1.0.0 overstated the harm of quantization there, in one case by 23 points. A
  review of version 1.0.0 found this. 6,191 of 944,450 grades changed (0.7%).
- **Audit.** A third blinded audit, on 1,000 new responses and with the parser frozen before the judges ran
  (`data/grading_audit/v3/`): 1.5% of the grades change under two judges, compared with 2.1% for the old parser on the
  same responses.
- **Labels.** 74 instead of 78 transitions are harmful, and 57 instead of 58 have a certain label.
  `experiments/benchmark/labels.py` recomputes them from the banks. The 24 new runs per item behind the least certain
  labels are now in `data/banks/bank_validation.npz`.
- **What changed in the results.** The decision errors of the valid gates fall by up to two points from 250 calls on. The
  main findings stay the same. The order of these gates changes only where they were close: at 250 calls `replay x3` is now
  ahead of `replay`, and at 1,000 calls `stratified` ahead of `language+recurrence`.
- **Leaderboard.** A new column shows the decision error on the transitions with a certain label, next to the one on all
  transitions.
- **New analyses.** Labels from questions that a gate never saw, also for your own gate
  (`experiments/benchmark/unseen_questions.py`); how often the rule for harm calls an unchanged configuration harmful
  (`label_noise.py`); how many different responses a gate sees at each budget (`repeated_responses.py`); and how often a
  configuration gives its answer before the working (`answer_first.py`).
- **Documents.** The guide warns that the public datasets run out of new responses at large budgets.
- **Correction of the README.** The command that rebuilt a bank from the raw responses left out an option, so that the runs
  were split into other pools than in the released bank. `scripts/export_banks.py` rebuilds all banks with the right
  options. The released banks were not affected.
- **The study behind the benchmark** (`docs/STUDY.md`) was not run again. Its result files still rest on parser v2.2; the tag
  `v1.0.0` has the banks that belong to them.

## 1.0.0

The first version of the benchmark.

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
