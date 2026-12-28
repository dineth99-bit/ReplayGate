# The study behind the benchmark

ReplayGate began as a study: **"Did the Old Bugs Come Back? What Failure-Derived Test Suites Measure in Multilingual LLM
Release Gating."** It asked what replay suites measure (Q1), how much multilingual protection each evaluation budget buys
(Q2), and whether the answers hold when a model is updated step by step (Q3). The benchmark uses the same outcome bank and
the same tests. This page maps every table and figure of the study to its script and result file.

**Differences between the study and the benchmark.** Rates in the two differ for three reasons:

- *Source of the replay suites.* In the study, the bugs of a suite always come from a smaller model of the same family, also
  in the 20 of 105 releases in which the candidate is that model. Replay catches such a return to the earlier version almost
  always. The benchmark takes the bugs from other models in these releases, so replay misses more there.
- *Error level.* The study gives the stratified gate 2.5% per decision, because it spends 5% over a sequence. The benchmark
  gives every gate the same 5%.
- *Budgets.* The study uses fixed numbers of paired runs, the benchmark call budgets.
- *Grader.* The result files of the study were computed with parser v2.2, the grader of version 1.0.0. The benchmark uses
  parser v3.0 since version 2.0.0, and the outcome banks in `data/banks/` hold its grades. The study was not run again. The
  correction matters most for 4-bit weights in Chinese and Swahili on questions with a number as the answer
  ([data card](../data/DATA_CARD.md#grading)): the study overstates the harm of quantization there.

## Reproducing the study

Use the tag `v1.0.0`, whose banks hold the grades of the study:

```bash
git checkout v1.0.0
bash scripts/reproduce_all.sh          # about 80 minutes on 64 CPU cores; logs in logs/
git diff --stat                        # compare the regenerated files with the released ones
```

On the current version the same script runs too, but it gives other numbers, because the grades differ. It runs every
analysis in dependency order and overwrites the released result files. On the tag `v1.0.0`, with the released
seeds, every regenerated result table is byte-identical to the released one; only run metadata changes (the
timestamps in `analysis_manifest.json` files and in the metadata of the re-exported `data/banks/bank_ours_r3*.npz`,
whose outcome arrays are identical). The frozen label-validation set is rebuilt to
`results/label_validation/VALIDATION_SET.rebuilt.json`, identical to `data/protocol/VALIDATION_SET.json` except for
its freeze time.

**Raw responses.** Four steps read the graded raw responses rather than the `.npz` banks: the independently
collected gate runs, the second incident fix, the validation of uncertain labels and the sequential-fix
experiment (Q3). They are in a separate file of the release `v1.0.0` (the release `v2.0.0` has the same responses with the
new grades),
[ReplayGate-raw-responses.zip](https://github.com/dineth99-bit/ReplayGate/releases/download/v1.0.0/ReplayGate-raw-responses.zip)
(242 MB, 2.4 million responses
with raw text, grades, seeds and request settings). Unzip it at the repository root; it creates `data/raw/`.
Without it these steps are skipped and the released result files of those steps are used downstream.

Single steps can be run on their own from the repository root, for example:

```bash
bash experiments/main/run.sh                          # Q1/Q2 on all datasets (about 80 min)
python experiments/calibration/clustered_main.py mgsm # item-clustered gate comparison, one dataset
python experiments/calibration/summarize_clustered.py # pooled over datasets (Table 4, Figure 2)
python paper/make_figures.py                          # Figures 3-5
```

## Where each result comes from

`paper/NUMBER_REGISTER.md` lists every number in the study with its source file and column. By table and figure:

| Study | Script | Result file |
|---|---|---|
| Table 1 (gates) | `replaygate/analysis/gates.py`, `clustered.py` | — |
| Figure 1c, Tables 20–22 (language-specific regressions) | `experiments/main/run.sh` | `results/main/<ds>/language_specific_regressions.csv` |
| Table 2 (headline results) | `experiments/main/run.sh`, `experiments/calibration/*` | `results/main/<ds>/`, `results/calibration/CL_breakdown.csv`, `pool_resampled_aa_summary.csv`, `<ds>/pool_resampled_seq.csv` |
| Table 3, Table 52 (calibration) | `experiments/calibration/pool_resampled_aa.py` | `results/calibration/pool_resampled_aa_summary.csv` |
| Table 4, Figure 2 (matched cost and error budget) | `experiments/calibration/clustered_main.py`, `summarize_clustered.py`, `paper/make_figure_cost_miss.py` | `results/calibration/CL_metrics.csv`, `CL_paired.csv` |
| Table 5, Table 56 (sequential fixes) | `experiments/sequential/analyze.py` | `results/sequential/R4_*.csv`, `data/protocol/versions.json` |
| Figure 3, Table 19 (Equation 4) | `experiments/main/run.sh`, `experiments/fresh_runs/`, `paper/make_figures.py` | `results/main/<ds>/rtm.csv`, `results/fresh_runs/rtm_oos.csv` |
| Figure 4 (traffic skew) | `experiments/main/run.sh`, `paper/make_figures.py` | `results/main/<ds>/skew__replay_fixed.csv` |
| Figure 5 (cost of language coverage) | `experiments/main/run.sh`, `paper/make_figures.py` | `results/main/ours/budget.csv`, `results/matched/ours/budget_prop_summary.csv` |
| Tables 6–9 (models, datasets, protocol) | — | `configs/`, `manifests/`, `data/items/`, `data/protocol/protocol_table.csv` |
| Tables 10–11 (grading audit) | — | `data/grading_audit/` |
| Tables 12–13, 15 (translation review) | `experiments/translation_review/compare.py` | `results/translation_review/` |
| Tables 14, 16–18, 57 (full, strict, all templates, leave one language out) | `experiments/main/run.sh` | `results/main*/`, `results/all_templates*/`, `results/leave_one_language_out/` |
| Tables 23–31, 34, 37–42 (suites, transfer, pooled, matched baselines, ablations, schedules, model groups, incident fixes) | `experiments/main/run.sh` | `results/main/`, `results/matched/summary_*.csv`, `results/matched/B2_*.csv`, `S30_pairs.csv` |
| Tables 31–33, 35, 36, 47, 49 (robustness) | `experiments/robustness/*` | `results/robustness/O*.csv` |
| Tables 41, 43–45 (second incident fix) | `experiments/second_fix/run.py` | `results/second_fix/` |
| Table 46 (fresh gate outcomes) | `experiments/fresh_runs/*` | `results/fresh_runs/` |
| Table 48 (label stability) | `experiments/main/run.sh` | `results/main/<ds>/truth_uncertainty.csv` |
| Tables 50–51 (curation vs. suite size) | `experiments/curation/*` | `results/curation/P5_*.csv` |
| Table 53 (certified labels) | `experiments/calibration/certified.py` | `results/calibration/CERT_*.csv` |
| Table 54 (independently collected runs) | `experiments/calibration/independent_*.py` | `results/calibration/independent_*_summary.csv` |
| Table 55 (label validation) | `experiments/label_validation/validate_labels.py` | `results/label_validation/` |

Result file names keep the short analysis codes used inside the scripts (for example `O3_budget.csv`,
`CL_metrics.csv`, `R4_proposals.csv`, `summary_A2_pooled.csv`); each script's docstring says what it writes.

## Design in brief

- **Run pools.** Each item is answered 12 times at T=0.7 on our benchmark (10 on the public sets) and once at T=0.
  Runs are split by index into a *select* pool (production incidents, fix verification), a *gate* pool (what
  gates observe) and a *truth* pool (estimated failure probabilities); truth-only runs join the truth pool.
- **Traffic and labels.** 80/8/6/4/2% for en/es/zh/hi/sw, the two tasks of a language weighted equally. A release
  is labelled worse at more than 1 point overall and has a language regression at more than 2 points in one
  language.
- **Suites.** Unfixed suites hold incidents as they occurred; fixed suites hold items an earlier release failed
  that pass a verification run of the current one (fix the bug, then add the test).
- **Gates.** G0/G1 compare with recorded outcomes; G2 reruns both versions on the suite; G3 tests a
  traffic-weighted sample; G3L tests each language; G4 combines population, per-language (with an allocation
  floor) and recurrence tests under one error budget, spent over releases as α/(k(k+1)). Replayed decisions use
  item-clustered versions of the G3 and G4 tests (`replaygate/analysis/clustered.py`).
