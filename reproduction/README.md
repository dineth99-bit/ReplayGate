# Reproducing the benchmark paper

```bash
pip install -r requirements.txt && pip install -e .
bash reproduction/run_all.sh        # about three minutes on 64 CPU cores; no GPU, no download
git status --short                  # no output: the regenerated files are byte-identical to the released ones
```

The files are byte-identical with the pinned versions of `requirements.txt` (Python 3.12). With other versions, the
numbers agree and `run.json`, which records the versions, differs. `JOBS=8 bash reproduction/run_all.sh` sets the
number of processes (default: all cores but two); the results do not depend on it.

`run_all.sh` runs the steps below in order. Each step can also be run on its own.

| Step | Command | Writes |
|---|---|---|
| 1. Reference gates on all tracks | `python -m replaygate benchmark` | `results/benchmark/{releases,decisions,scores,differences,tradeoff,separation,sequences,histories,histories_by_proposal}.csv`, `run.json`, `leaderboard.md` |
| 2. The gate of the case study, as a submitted gate | `python -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck --out results/gates/replay_check` | `results/gates/replay_check/` |
| 3. Thresholds, costs, stability, public data only, kinds of change, validity | `experiments/benchmark/sensitivity.py` | `thresholds.csv`, `weights.csv`, `stability.csv`, `public_only.csv`, `transfer.csv`, `by_change.csv`, `by_change_differences.csv`, `validity.csv` |
| 4. Information per paired run | `experiments/benchmark/information.py` | `information.csv` |
| 5. Case study: settings, hold-outs by dataset and by model family, costs | `experiments/benchmark/case_study.py` | `tuning_grid.csv`, `tuning_choices.csv`, `tuning_heldout.csv`, `tuning_parts.csv`, `tuning_costs.csv` |
| 6. Later runs, strict grading, returns to the earlier version | `experiments/benchmark/robustness.py` | `fresh.csv`, `strict.csv`, `returns.csv`, `histories_check.csv` |
| 7. Audit of the grader, from the stored judgments | `experiments/benchmark/grading_audit.py analyze` | `data/grading_audit/v2/{results,summary,disagreements}.csv` |
| 8. Leaderboard, tables, figures and numbers | `reproduction/leaderboard.py`, `reproduction/generate_tables.py` (figures: `figures.py`) | `LEADERBOARD.md`, `reproduction/generated/` |

Files without a folder are in `results/benchmark/`. Step 7 makes no model calls: it scores the judgments that are stored
under `data/grading_audit/v2/judgments/`. The sample of the audit was drawn from the raw responses
(`grading_audit.py sample --raw data/raw`), which are a separate file of the release (see below).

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
| Table 9, audit of the grader by language | `tab_audit.tex` |
| Table 10, generated against public data | `tab_transfer.tex` |
| Table 11, decision error and unchanged pairs at every budget | `tab_budgets_err.tex`, `tab_budgets_fb.tex` |
| Table 12, both kinds of error at every budget | `tab_budgets_ship.tex`, `tab_budgets_block.tex` |
| Table 13, mix-ups | `tab_mixups.tex` |
| Table 14, missed regressions by language | `tab_perlanguage.tex` |
| Table 15, the main comparison under other choices | `tab_checkbest.tex` |
| Table 16, traffic mixes | `tab_traffic.tex` |
| Table 17, thresholds for harm | `tab_thresholds.tex` |
| Table 18, other costs of the two errors | `tab_weights.tex` |
| Table 19, datasets and baselines | `tab_stability.tex` |
| Table 20, the stricter validity check | `tab_validity.tex` |
| Table 21, strict grader and later runs | `tab_checks.tex` |
| Table 22, sequences, histories, returns | `tab_sequences.tex` |
| Table 23, case study | `tab_case.tex` |
| Table 24, case study in detail | `tab_caselong.tex` |
| Numbers in the text | `numbers.tex`, `numbers.csv` |

The other tables in this folder hold scores that the paper does not show.

## Checks

```bash
(cd data/banks && sha256sum -c SHA256SUMS)                   # the outcome banks are the released ones
(cd data/grading_audit/v2 && sha256sum -c FROZEN.sha256)     # the audit's sample and packets are the frozen ones
pytest -q                                                    # 333 tests
```

`FROZEN.sha256` reports one mismatch, `PROTOCOL.md`: its section "Deviations" was filled in after the judges ran, as
the protocol requires. The plan above that section is unchanged; the end of the file says how to check this, and a test
does it.

## Where the data come from

The outcome banks in `data/banks/` are the starting point. They were exported from the graded raw responses, which are in a
separate file of the release `v1.0.0` (`ReplayGate-raw-responses.zip`, 242 MB; the main README has the link and the
command that rebuilds a bank). `experiments/benchmark/export_extra_banks.py`
rebuilds two of the banks from it, and `scripts/export_tables.py` rebuilds the open tables.
