# Changelog

The version number belongs to the benchmark, not only to the code. Results are comparable within a major version: a
change to the outcome bank, to the pools of runs, to the thresholds for harm, to the grader or to the definition of a
score raises the major version, and all result files are regenerated. New gates, new analyses and corrections of the
documents raise the minor or the patch version. Corrections of the data are also listed in `data/DATA_CARD.md`.

## 2.2.1

Corrections of the wording and four additions to the analyses, after a third review of a draft of the paper. All banks, labels, gates and
scores are the same as in 2.2.0, and the raw responses of the prompt track stay a file of the release `v2.2.0`.

- **Labels of the prompt track** (`experiments/prompt_changes/label_changes.py`): how many wrong labels turn a lead around, and the leads
  when all labels are drawn anew. 32 of the 45 labels are uncertain. The lead of `replay + check` over `stratified` survives any two
  wrong labels, but 9 of the 4,960 choices of three turn it around. For two other leads, two labels can be enough.
- **Audit of the grader.** `harm.csv` and `later_judges_harm.csv` have a second interval for the corrected harm, from Wilson intervals. The planned
  normal interval has no width when the judges change no sampled grade. The planned one is still there, and the protocol lists the addition.
- **Other costs of the two errors.** `tuning_costs.csv` now has `fixed questions` as well as `replay + check`.
- **More exact wording.** The 5.3% of a gate that knows the true classes is the mean of a simulation, not the lowest possible error. The bound
  on false blocks of `early stopping` needs a condition on every next question, which an unchanged model meets but a version that
  is no worse on average need not. The predictions of the prompt track are described by their sign and by the number of clear
  comparisons. Past failures are recommended only to teams that already grade many production answers, with a check on their own data.

## 2.2.0

A third submitted gate, a track with new changes of the prompt, and further analyses, after a second review of a draft of the
paper. The main bank, its labels and all scores of the reference gates and of the first two submitted gates are the same as in 2.0.0.

- **Prompt track** (`experiments/prompt_changes/`, `data/protocol/PROMPT_TRACK.md`). 45 transitions that played no part in the design of
  a gate: three deployed models, three changes of the prompt and five datasets. The gates, the scores and five predictions were
  fixed before the responses were analysed. All five predictions hold, four of them clearly. One finding of
  the main track does not repeat: with 4,000 calls, `replay` is not clearly worse than `stratified`. The track has 450,040 new
  responses, in the banks `prompts_<dataset>.npz`; `after.csv` has comparisons that were chosen after the outcomes were known.
- **Gate `early stopping`** (`examples/early_stopping.py`). It looks at the results after every 100 calls and stops as soon as the new
  version is clearly worse. Its test stays valid at every look. `experiments/benchmark/early_stopping.py` measures what this saves
  (42% of the calls on harmful transitions at a budget of 4,000) and what it costs (a decision error of 22.1% instead of 18.0%).
- **Harmless transitions** (`harmless.py`): the spread behind the mean, and all scores without each deployed model. Three of the 31
  harmless transitions make up 56% of the blocks of `replay`, and without Qwen3-8B as the deployed model it blocks 5.1% instead of 16.2%.
- **Production volume** (`production_volume.py`): suites from 250 to 40,000 graded production answers instead of 4,000.
- **Lowest possible error** (`noise_floor.py`): labels that are estimated twice, and a simulated gate that knows the true classes.
- **Alarm of `replay + check`** (`alarm.py`): the alarm from a test on the sample instead of the past failures, and no alarm.
- `scripts/build_runs.py` has the options `--used-only` and `--sample`, and `replaygate/tasks/prompts.py` the three new prompts. The
  old prompts are unchanged.
- The reproduction script has 24 steps and takes about six minutes with 40 processes.

## 2.1.1

The banks, the labels, the grader and all scores are the same as in 2.1.0. The raw responses stay a file of the release
`v2.0.0`.

- **Audit of the grader.** A judge from another provider (`judge_c`) read the 1,000 responses of the third audit. Alone it
  would change 1.9% of the grades (95% interval 0.7 to 5.1); the two planned judges would change 1.6% and 1.5%. All three
  report the same final answer in 98.9% of the bank. The judge was added after the results were known, so it is scored apart
  (`later_judges.csv`, `later_judges_harm.csv`) and the main results stay those of the two planned judges.
- `grading_audit_v3.py analyze` scores every folder under `data/grading_audit/v3/later_judges/` in this way.
- No person has filled in the sheet of `human_audit/grading_check.py` yet.

## 2.1.0

New analyses, a second submitted gate and corrections of the documents, after a review of a draft of the paper. The banks,
the labels and all scores of the reference gates and of `replay + check` are the same as in 2.0.0. The raw responses stay
a file of the release `v2.0.0`.

- **Leaderboard.** The gate `fixed questions` moved from `experiments/benchmark/unseen_questions.py` to
  `examples/fixed_questions.py`, ran with the released settings and is on the leaderboard. It has the lowest decision
  error at 4,000 calls (11.6%), and at 250 calls the highest of all valid gates that run a test (43.5%).
- **Correction.** The description of `replay + check` said that its sample gives all languages equal shares. In fact a
  language gets its traffic share but at least 1/L, scaled to sum to one: 50% English and 12.5% for each other language.
  Calls that the suite leaves go to the sample. The code was right and did not change. The new parameter `floor` sets other
  shares, and `check_sample.py` compares them.
- **Labels** (`label_checks.py`): labels that also use the 24 later runs per item, labels with joint intervals, and the
  rate of harmful transitions that ship with certain and with uncertain labels apart.
- **Later runs** (`later_runs.py`): the gates draw from 24 runs per item instead of two, on 52 public transitions.
- **Shared models** (`dependence.py`): the main comparisons with checkpoints as the resampled unit, and without each model,
  family, checkpoint and dataset.
- **Human audit.** `human_audit/grading_check.py` prepares and scores a sheet of 60 Chinese and Swahili responses in which
  the grader and its predecessor read different answers. Nobody has filled it in yet.
- The reproduction script has 17 steps and takes about six minutes with 40 processes.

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
