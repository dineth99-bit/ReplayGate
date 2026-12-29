# Reproducing the benchmark paper

```bash
pip install -r requirements.txt && pip install -e .
bash reproduction/run_all.sh        # about six minutes with 40 processes; no GPU, no download
git status --short                  # no output: the regenerated files are byte-identical to the released ones
```

The files are byte-identical with the pinned versions of `requirements.txt` (Python 3.12). With other versions, the
numbers agree and `run.json`, which records the versions, differs. `JOBS=8 bash reproduction/run_all.sh` sets the
number of processes (default: all cores but two); the results do not depend on it.

`run_all.sh` runs the steps below in order. Each step can also be run on its own.

| Step | Command | Writes |
|---|---|---|
| 1. Reference gates on all tracks | `python -m replaygate benchmark` | `results/benchmark/{releases,decisions,scores,differences,tradeoff,separation,sequences,histories,histories_by_proposal}.csv`, `run.json`, `leaderboard.md` |
| 2. *replay + check*, as a submitted gate | `python -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck --out results/gates/replay_check` | `results/gates/replay_check/` |
| 3. *fixed questions*, as a submitted gate | `python -m replaygate benchmark --gate examples/fixed_questions.py:FixedQuestions --out results/gates/fixed_questions` | `results/gates/fixed_questions/` |
| 4. Thresholds, costs, stability, public data only, kinds of change, validity | `experiments/benchmark/sensitivity.py` | `thresholds.csv`, `weights.csv`, `stability.csv`, `public_only.csv`, `transfer.csv`, `by_change.csv`, `by_change_differences.csv`, `validity.csv` |
| 5. Information per paired run | `experiments/benchmark/information.py` | `information.csv` |
| 6. Case study: settings, hold-outs by dataset and by model family, costs | `experiments/benchmark/case_study.py` | `tuning_grid.csv`, `tuning_choices.csv`, `tuning_heldout.csv`, `tuning_parts.csv`, `tuning_costs.csv` |
| 7. Where the calls of *replay + check* go, and other language shares | `experiments/benchmark/check_sample.py` | `check_calls.csv`, `check_sample.csv` |
| 8. Later runs on our items, strict grading, returns to the earlier version | `experiments/benchmark/robustness.py` | `fresh.csv`, `strict.csv`, `returns.csv`, `histories_check.csv` |
| 9. Labels from questions that a gate never saw | `experiments/benchmark/unseen_questions.py` | `unseen_questions.csv`, `unseen_questions_splits.csv`, `unseen_questions_differences.csv` |
| 10. Noise of the labels | `experiments/benchmark/label_noise.py` | `label_noise.csv` |
| 11. Labels from more runs, joint intervals, certain and uncertain labels apart | `experiments/benchmark/label_checks.py` | `labels_30_runs.csv`, `label_checks.csv`, `certain_only.csv` |
| 12. Main comparisons with other units resampled, and without each model or dataset | `experiments/benchmark/dependence.py` | `clusters.csv`, `leave_out.csv` |
| 13. Repeated responses at each budget | `experiments/benchmark/repeated_responses.py` | `repeated_responses.csv` |
| 14. Gates that draw from 24 later runs per item, public datasets | `experiments/benchmark/later_runs.py` | `later_runs.csv`, `later_runs_differences.csv` |
| 15. Tests that ignore repeated items | `experiments/calibration/pool_resampled_aa.py --out results/benchmark` | `pool_resampled_aa_summary.csv` |
| 16. The two audits of the grader, from the stored judgments | `experiments/benchmark/grading_audit.py analyze`, `grading_audit_v3.py analyze` | `data/grading_audit/v2/{results,summary,disagreements}.csv`; the same, `harm.csv`, `parsers.csv`, `later_judges.csv` and `later_judges_harm.csv` in `data/grading_audit/v3/` |
| 17. Leaderboard, tables, figures and numbers | `reproduction/leaderboard.py`, `reproduction/generate_tables.py` (figures: `figures.py`) | `LEADERBOARD.md`, `reproduction/generated/` |

Files without a folder are in `results/benchmark/`. Step 16 makes no model calls: it scores the judgments that are stored
under `data/grading_audit/v2/judgments/`, `v3/judgments/` and `v3/later_judges/`. The samples of the audits were drawn from the raw responses,
which are a separate file of the release (see below).

`reproduction/generated/numbers.csv` lists every number that the text can quote, with its source file and how it is
computed.

| In the paper | File in `reproduction/generated/` |
|---|---|
| Figure 1, the problem, the benchmark and four gates on one transition | `fig_overview.pdf` |
| Figure 2, both kinds of error against the call budget | `fig_cost.pdf` |
| Figure 3, why replay stops improving | `fig_tradeoff.pdf` |
| Table 1, related frameworks | written by hand |
| Table 2, the outcome bank | `tab_bank.tex` |
| Table 3, the reference gates | written by hand from `replaygate/benchmark/gates.py` |
| Table 4, main results | `tab_main.tex` |
| Table 5, kinds of change | `tab_bychange.tex` |
| Table 6, non-English users | `tab_languages.tex` |
| Table 7, the models | written by hand from `configs/main/` |
| Table 8, transitions by kind of change | `tab_changes.tex` |
| Table 9, decision error with other labels | `tab_labelchecks.tex` |
| Table 10, audit of the grader by layer | `tab_audit3.tex` |
| Table 11, answers before the working | `tab_answerfirst.tex` |
| Table 12, generated against public data | `tab_transfer.tex` |
| Table 13, *replay + check* with other language shares | `tab_split.tex` |
| Table 14, decision error and unchanged pairs at every budget | `tab_budgets_err.tex`, `tab_budgets_fb.tex` |
| Table 15, both kinds of error at every budget | `tab_budgets_ship.tex`, `tab_budgets_block.tex` |
| Table 16, mix-ups | `tab_mixups.tex` |
| Table 17, missed regressions by language | `tab_perlanguage.tex` |
| Table 18, the main comparison under other choices | `tab_checkbest.tex` |
| Table 19, traffic mixes | `tab_traffic.tex` |
| Table 20, thresholds for harm | `tab_thresholds.tex` |
| Table 21, other costs of the two errors | `tab_weights.tex` |
| Table 22, datasets and baselines | `tab_stability.tex` |
| Table 23, questions that the gate never saw | `tab_unseen.tex` |
| Table 24, the stricter validity check | `tab_validity.tex` |
| Table 25, strict grader and later runs on our items | `tab_checks.tex` |
| Table 26, later runs on the public datasets | `tab_laterruns.tex` |
| Table 27, main comparisons without each model or dataset | `tab_dependence.tex` |
| Table 28, sequences, histories, returns | `tab_sequences.tex` |
| Table 29, case study | `tab_case.tex` |
| Table 30, case study in detail | `tab_caselong.tex` |
| Numbers in the text | `numbers.tex`, `numbers.csv` |

The other tables in this folder hold scores that the paper does not show.

## Checks

```bash
(cd data/banks && sha256sum -c SHA256SUMS)                   # the outcome banks are the released ones
(cd data/grading_audit/v2 && sha256sum -c FROZEN.sha256)     # the sample and packets of the audits are the frozen ones
pytest -q                                                    # 388 tests
```

`FROZEN.sha256` reports one mismatch, `PROTOCOL.md`: its section "Deviations" was filled in after the judges ran, as
the protocol requires. The plan above that section is unchanged; the end of the file says how to check this, and a test
does it. The same test covers `data/grading_audit/v3/`, whose list also holds the parser (`replaygate/answers.py`).

## Where the data come from

The outcome banks in `data/banks/` are the starting point. They were exported from the graded raw responses, which are in a
separate file of the release `v2.0.0` (`ReplayGate-raw-responses.zip`, 240 MB; the main README has the link). With this file
unzipped at the root of the repository, these commands go the whole way, from the texts to the labels:

```bash
python scripts/export_banks.py --regrade              # grade all responses again, export the main banks
python experiments/benchmark/export_extra_banks.py    # the later runs, the two histories, the runs behind the labels
python experiments/benchmark/labels.py                # intervals and classes of the labels
python scripts/export_tables.py                       # the open tables
python experiments/benchmark/answer_first.py          # answers before the working
```

The outcomes, labels and tables come out as released. The `.npz` files differ in their bytes, because they also store the
time of the export.
