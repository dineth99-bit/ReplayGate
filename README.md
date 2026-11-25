# ReplayGate

Code and data for the paper **"Did the Old Bugs Come Back? What Failure-Derived Test Suites Measure in
Multilingual LLM Release Gating."**

Teams often turn production failures into regression tests and decide on those tests whether a new LLM
release ships. This repository holds everything behind the paper's three questions:

- **Q1:** what such replay suites measure.
- **Q2:** how much multilingual protection each evaluation budget buys.
- **Q3:** whether the answers hold up under sequential, incident-driven development.

It contains:

- the benchmark generator;
- graders;
- the outcome-bank builder;
- the release gates (G0–G4) and the analysis code;
- the frozen item files and model configurations;
- the graded outcome banks;
- the summary result tables that the paper's numbers come from.

All analyses run on a CPU from the included outcome banks. You need GPUs only to collect new model
responses.

## Contents

The directory names follow the order in which the analyses were run. The table says what each one holds.

| Path | Contents |
|---|---|
| `replaygate/` | The Python package (see [Package layout](#package-layout)). |
| `tests/` | Unit and end-to-end tests (225 tests, about 30 s). |
| `data/` | Frozen item files with SHA-256 manifests. Our benchmark (`ours*.jsonl`), the four public benchmarks as rendered for this study (`belebele`, `gmmlu`, `mgsm`, `xquad`), and the fresh cases of the sequential-fix experiment with their development/hidden split (`r4*.jsonl`). |
| `phase4/` | Configuration manifests of the main outcome bank, one per dataset. Each records the weight file and its hash, the engine build, server flags and request settings. |
| `revision/` | Driver for the main analyses (`run_all_v2.sh`) and the scripts it calls. Also holds `banks_v2/`, the graded outcome banks (lenient and strict grading, `Bank.load(path)`), and `A_v2/`, the matched-replicate analyses and their summaries. |
| `results_v2*/` | Output of `analyze-suite` / `analyze-extras` / `pool`, lenient (`results_v2`) and strict (`results_v2_strict`) grading. Also the all-templates sensitivity analysis (`*_sens_all`) and leave-one-language-out (`results_v2_lolo`). Per-replicate `raw/` tables are not included; the driver regenerates them. |
| `phase7/` | Template exclusions from the translation review (`review_exclusions.csv`) and the hand audit of the grader (`GRADING_AUDIT.csv`). |
| `phase10/` | Robustness analyses: matched budgets, curated incidents, item split, gray-zone releases, number of languages, independently collected gate outcomes (`fresh/`) and the second targeted fix (`fix2/`). |
| `phase11/` | Item-clustered tests and calibration over pool realisations; estimated vs. certified labels; curation vs. suite size; the sequential incident-driven fix experiment (`dev/`, `configs_r4.json`, `analyze_r4.py`); validation of uncertain truth labels (`validation/`); the protocol table (`protocol_table.csv`). |
| `serve/` | llama.cpp server launcher with the paper's flags, and the weight download/convert/quantize script. |
| `manifests/` | SHA-256 hashes of every weight file, item file and downloaded source file. |
| `examples/` | Example configuration files for the command-line interface. |

### Package layout

| Module | Role |
|---|---|
| `replaygate/tasks/` | Benchmark generator: arithmetic (six reasoning structures) and versioned-record lookup, rendered in en, es, zh, hi and sw (`languages.py`, `arithmetic.py`, `lookup.py`). Also prompt construction (`prompts.py`), release patches and the frozen instruction sentences (`patches.py`), and loaders for the public benchmarks (`external.py`). |
| `replaygate/answers.py` | Answer extraction and grading (lenient v2.2 and strict). |
| `replaygate/models/` | OpenAI-compatible HTTP client (standard library only) and configuration files. |
| `replaygate/bank/` | Outcome-bank builder (resumable sqlite store, per-run seeds) and export to `.npz`. |
| `replaygate/analysis/` | Worlds (run pools for selection, gating and truth), suites (replay, fixed replay, amplified, random, cross-rendered), gates G0–G4, experiments, pooled estimates, item-clustered tests and reports. |
| `replaygate/stats.py` | Exact McNemar and binomial tests, Wilson intervals, e-processes. |

## Setup

The code was run with Python 3.12 (numpy 2.5, scipy 1.18, pandas 3.0, matplotlib 3.11). It needs
Python 3.10 or later.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[test]"
pytest -q                    # 225 tests, about 30 s; includes an end-to-end run against a fake model server
```

`pip install datasets` is needed only to rebuild the public-benchmark item files from Hugging Face
(`add-external --source hf`).

## Reproducing the analyses (CPU only)

Run every command from the repository root. Each step overwrites the corresponding result files that ship
with the repository, so `git diff` shows any difference. With the same seeds the outputs are byte-identical.

### 1. Main analyses: Q1, Q2, strict grading, sensitivity

```bash
bash revision/run_all_v2.sh       # about 80 min on 64 cores; logs in revision/logs_v2/
```

The driver does the following for all five datasets:

1. Runs `analyze-suite` and `analyze-extras` (lenient and strict grading).
2. Runs the all-templates sensitivity analysis and leave-one-language-out.
3. Pools estimates across datasets.
4. Runs the matched-replicate analyses (`revision/run_phaseA*.py`) and their summaries.
5. Runs the first targeted fix and the 30B scale check (`revision/run_B2_30B_v2.py`).

To run one piece on its own:

```bash
python -m replaygate analyze-suite --out results_v2 --exclude-invalid --pool-fractions 0.25,0.375,0.375 \
       --banks ours=revision/banks_v2/bank_ours.npz,mgsm=revision/banks_v2/bank_mgsm.npz
python revision/run_phaseA.py mgsm       # about 1 min
```

### 2. Robustness, item-clustered tests and calibration

```bash
for d in ours belebele mgsm global_mmlu xquad; do
  python phase10/run_offline.py $d        # matched budgets, curated incidents, item split
  python phase11/clustered_main.py $d     # main gate comparisons with item-clustered tests
  python phase11/pool_resampled_seq.py $d # A/A sequences over pool realisations
  python phase11/run_p5.py $d             # curation vs. suite size
done
python phase10/o1_ablation_paired.py; python phase10/o2_grayzone.py; python phase10/o7_languages.py
python phase10/summarize_r3.py
python phase11/summarize_clustered.py; python phase11/pool_resampled_aa.py; python phase11/summarize_p5.py
python phase11/certified.py; python phase11/weights_check.py
```

### 3. Analyses that read the raw responses

Some scripts read the graded raw responses (sqlite), not the `.npz` banks. These are the independently
collected gate outcomes, the second targeted fix, the sequential-fix experiment and the label validation.
The raw responses take about 230 MB compressed and come as a separate archive,
`replaygate_raw_outcomes.zip`. Unzip it at the repository root: it restores `phase4/bank_*.sqlite`,
`phase10/*.sqlite`, `phase11/r4_*.sqlite` and `phase11/validation/val_*.sqlite`. Then run:

```bash
python phase10/run_fresh.py; python phase10/summarize_fresh.py        # independently collected gate outcomes
python phase11/independent_pools.py; python phase11/independent_clustered.py; python phase11/clustered_aa.py
python phase10/run_fix2.py                                             # second targeted fix
python phase11/analyze_r4.py                                           # sequential incident-driven fixes (Q3)
python phase11/validation/validate_labels.py                           # validation of uncertain truth labels
```

### Where each result in the paper comes from

| Paper element | Script(s) | Result file(s) |
|---|---|---|
| Headline results (A/A, power, disagreement, non-English miss) | `revision/run_all_v2.sh`, `phase11/clustered_main.py`, `phase11/summarize_clustered.py`, `phase11/pool_resampled_*.py` | `results_v2/<ds>/{type1_aa,power,disagreement,rtm}.csv`, `phase11/CL_breakdown.csv`, `phase11/out/<ds>/pool_resampled_seq.csv` |
| Calibration of replayed decisions | `phase11/pool_resampled_aa.py`, `phase11/independent_*.py` | `phase11/pool_resampled_aa_summary.csv`, `phase11/independent_*_summary.csv` |
| Calls vs. non-English miss; comparisons at matched cost | `phase11/clustered_main.py`, `phase11/summarize_clustered.py` | `phase11/CL_metrics.csv`, `phase11/CL_paired.csv` |
| Language-specific regressions (Figure 1) | `analyze-extras` | `results_v2/<ds>/language_specific_regressions.csv` |
| Sequential incident-driven fixes (Q3) | `phase11/dev/step.py`, `phase11/run_hidden.py`, `phase11/analyze_r4.py` | `phase11/R4_proposals.csv`, `R4_policies.csv`, `R4_versions.csv`, `phase11/dev/versions.json` |
| G4 component ablation | `revision/run_phaseA2.py`, `revision/summarize_A2.py`, `phase10/o1_ablation_paired.py` | `revision/A_v2/summary_A2_pooled.csv`, `phase10/O1_ablation_paired.csv` |
| Matched budgets, curated incidents, item split, sequential false blocks | `phase10/run_offline.py`, `phase10/summarize_r3.py` | `phase10/O3_budget.csv`, `O4_*.csv`, `O5_split.csv`, `O6_sequential.csv` |
| Curation vs. suite size | `phase11/run_p5.py`, `phase11/summarize_p5.py` | `phase11/P5_curation.csv`, `P5_paired.csv` |
| Gray-zone releases; more languages | `phase10/o2_grayzone.py`, `phase10/o7_languages.py` | `phase10/O2_grayzone.csv`, `O7_languages.csv` |
| Fresh gate outcomes; regression to the mean out of sample | `phase10/run_fresh.py`, `phase10/summarize_fresh.py` | `phase10/fresh/` |
| Estimated vs. certified labels | `phase11/certified.py` | `phase11/CERT_*.csv` |
| Validation of uncertain labels | `phase11/validation/validate_labels.py` | `phase11/validation/labels_validated.csv`, `summary*.json` |
| First and second targeted fix; 30B scale check | `revision/run_B2_30B_v2.py`, `phase10/run_fix2.py` | `revision/A_v2/B2_*.csv`, `S30_pairs.csv`, `phase10/fix2/` |
| Results per model family | `revision/summarize_by_family.py` | `revision/A_v2/summary_by_family.csv` |
| Strict grading; all templates; leave one language out | `revision/run_all_v2.sh` | `results_v2_strict/`, `results_v2*_sens_all/`, `results_v2_lolo/` |
| Grading audit; template review | — | `phase7/GRADING_AUDIT.csv`, `phase7/review_exclusions.csv` |
| Declared traffic weights; experimental protocol | `phase11/weights_check.py` | `phase11/weights_check.csv`, `phase11/protocol_table.csv` |

## Design in brief

- **Run pools.** The ground truth for a (configuration, item) pair is its failure frequency in a *truth*
  pool of runs. Incidents are selected with a *select* pool, and gates see only a *gate* pool, so the run
  that put an item into a suite is never reused as its rerun. Fractions are 0.25/0.375/0.375 of the
  T=0.7 runs; truth-only runs are added to the truth pool.
- **Estimands.** `d_pop` is the traffic-weighted change in failure rate and `d_<lang>` the change per
  language; positive means worse. Traffic is 80/8/6/4/2% for en/es/zh/hi/sw, with the two tasks weighted
  equally within each language. A release counts as a regression at more than 1 point overall or more
  than 2 points in a language.
- **Suites.** `replay` holds incidents as they occurred. `replay_fixed` (fix-then-add) holds items that
  failed under an earlier release and pass a verification run of the current one. Other suites are
  `amplified`, `random` and `cross_rendered`.
- **Gates.**
  - G0/G1 compare against outcomes recorded when the suite was created.
  - G2 reruns both releases on the suite.
  - G3 samples traffic; G3L tests each language.
  - G4 allocates one paired sample across languages (traffic share with a floor). It splits α between
    the population, the languages and recurrence on the fixed suite, and spends α over releases as
    α/(k(k+1)).
  - Item-clustered versions of the G3 and G4 tests restore calibration when replayed decisions reuse few
    stored runs per item.

## Collecting new model outputs (GPU)

1. **Weights.** `serve/weights/process_model.sh <hf_repo> <revision> <stem> yes` downloads a checkpoint at
   a pinned revision, converts it to BF16 GGUF and quantizes it to Q8_0 and Q4_K_M (llama.cpp release
   b11541, no importance matrix). Repositories and revisions are in the `artifact` field of each
   configuration. The expected hashes are in `manifests/sha256_weights.txt`.
2. **Server.** Build llama.cpp b11541 with CUDA and start one server per weight file:
   `LLAMA_SERVER=/path/to/llama-server MODELS_DIR=/path/to/models serve/serve.sh qwen3-8b-bf16`. Every
   configuration uses the same flags (`-ngl all --jinja --reasoning-format none -np 24 -c 98304 --seed 0 -fa on`).
3. **Responses.** Collect and export:

   ```bash
   python -m replaygate ping --items data/ours.jsonl --configs phase4/configs_final_v2_ours.json
   python -m replaygate build-bank --items data/ours.jsonl --configs phase4/configs_final_v2_ours.json \
          --runs 8 --t0-runs 1 --workers 24 --db bank_ours.sqlite
   python -m replaygate export-bank --db bank_ours.sqlite --items data/ours.jsonl \
          --configs phase4/configs_final_v2_ours.json --out bank_ours.npz
   ```

   Every request sends its sampling settings explicitly: temperature 0.7 or 0, `top_p` 1.0, `top_k` 0,
   `min_p` 0, `repeat_penalty` 1.0, at most 384 new tokens. Request seeds are derived from
   (configuration, item, run), so a rerun reproduces the same requests.

To try the pipeline without a GPU, use a simulated bank. It is for testing only and gives no evidence:

```bash
python -m replaygate sim-bank --items data/ours.jsonl --out bank_sim.npz
python -m replaygate analyze --bank bank_sim.npz --out results_sim --quick
```

### Rebuilding the item files

```bash
python -m replaygate make-items --cases 200 --seed 2026 --out data/ours.jsonl
python -m replaygate add-external --dataset belebele --languages en,es,zh,hi,sw --source data/external/belebele \
       --n 150 --seed 2026 --out data/belebele.jsonl          # unzip the official Belebele release there first
python -m replaygate add-external --dataset global_mmlu --languages en,es,zh,hi,sw --source hf --subset CA \
       --drop-misaligned --n 150 --seed 2026 --out data/gmmlu.jsonl
python -m replaygate add-external --dataset mgsm --languages en,es,zh,sw --n 150 --seed 2026 --out data/mgsm.jsonl
python -m replaygate add-external --dataset xquad --languages en,es,zh,hi --n 100 --seed 2026 --out data/xquad.jsonl
python phase11/make_items.py           # fresh cases of the sequential-fix experiment (seed 4040)
```

The shipped item files are the frozen versions used in the paper. Their hashes are in
`manifests/sha256_items.txt` and in the `.manifest.json` next to each file.

## Licences

- **Code:** Apache License 2.0 (`LICENSE`).
- **Our benchmark, its templates and the outcome data on it:** CC BY 4.0.
- **Item files and outcomes derived from public benchmarks:** they keep the source licence. Belebele,
  MGSM-Rev2 and XQuAD are CC BY-SA 4.0; Global-MMLU is Apache 2.0.
- **Model outputs:** outcomes of Llama 3.1 and Llama 3.2 models are subject to the Llama 3.1 and 3.2
  Community Licenses. Built with Llama. Gemma outputs are subject to the Gemma Terms of Use.
