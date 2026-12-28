# Data card: the ReplayGate outcome bank

The bank stores, for many model versions and many test items, whether repeated answers were right or wrong. It exists to
replay release decisions: to let a gate see some of the runs and to check its decision with others.

Only the model responses are real. Traffic, production failures and release decisions are replayed from the bank. No
configuration was deployed to users, and the 105 transitions are pairs of model configurations, not production releases.

| | |
|---|---|
| Responses | 944,450 graded responses (main bank) |
| Model versions | 19 configurations built from 8 open checkpoints (Qwen3, Gemma 3, Llama 3.1 and 3.2) |
| Items | 4,500 items in five datasets; 4,167 are used after the translation review (862,199 of the responses answer them) |
| Languages | English, Spanish, Chinese, Hindi, Swahili (MGSM without Hindi, XQuAD without Swahili) |
| Transitions | 105 pairs of a deployed configuration and a candidate; 78 are harmful under the benchmark's thresholds (more than 1 point worse overall or 2 points in a language, by the reference runs) |
| Size | 1.2 MB as `.npz` banks, 0.25 MB as one parquet file; raw responses 242 MB (1.5 GB unpacked), a separate file of the release `v1.0.0` |
| Licences | see [Licences](#licences); they differ by dataset |

## Files

| File | Content |
|---|---|
| `tables/outcomes.parquet` | one row per response: dataset, configuration, item, language, temperature, run, pool, wrong, parsed |
| `tables/items.csv` | one row per item: dataset, language, task, category, answer type, traffic weight, and whether the item is used |
| `tables/release_pairs.csv` | one row per transition: baseline, candidate, kind of change, source of the bugs in the replay suite, reference estimate of the change overall and per language, harmful or not |
| `tables/split_manifest.csv` | which run of each dataset belongs to which pool |
| `banks/bank_<dataset>.npz`, `banks/bank_<dataset>_strict.npz` | the same outcomes as arrays, for the primary and the strict grader; read by the benchmark |
| `banks/bank_ours_fresh.npz` | three more runs per item of our benchmark, collected later with new seeds |
| `banks/bank_sequential.npz` | the two development histories: a base model and five prompt changes each |
| `benchmark/labels.csv` | 95% intervals of the reference estimates and their class: regression, absence or uncertain |
| `grading_audit/v2/` | audit of the grader on 1,000 responses: protocol, sample, packets, judgments and results |
| `items/*.jsonl` | the item texts, prompt parts and answers, with SHA-256 manifests |
| `raw/` (separate file of the release: [ReplayGate-raw-responses.zip](https://github.com/dineth99-bit/ReplayGate/releases/download/v1.0.0/ReplayGate-raw-responses.zip)) | the response texts with grades, seeds and request settings |

`scripts/export_tables.py` writes the open tables from the banks. `banks/SHA256SUMS` lists checksums. A few more banks in
`banks/` (`bank_ours_all*`, `bank_ours_r3*`) hold sensitivity variants used by the analyses in `experiments/`.

## Items

| Dataset | Source and version | Sample | Answer |
|---|---|---|---|
| ours: arithmetic, lookup | generated from structured cases by `replaygate/tasks/`; answers are computed by code | 200 cases per task, each in 5 languages | integer, record ID |
| Belebele | official release (`Belebele.zip`) | 150 questions per language | A–D |
| Global-MMLU | `CohereLabs/Global-MMLU`, culturally agnostic subset, revision `0e619dbe` | 150 per language | A–D |
| MGSM-Rev2 | `google-research-datasets/MGSM-Rev2` | 150 per language | integer |
| XQuAD | `google-deepmind/xquad` | 100 per language | text span |

The public questions are fixed random samples (seed 2026) and are parallel across languages. Texts are unchanged. For
Global-MMLU we left out one subject (high school world history) in which many answers did not match across languages.
Checksums of all source files are in `manifests/sha256_sources.txt`.

## Models and responses

- **Versions.** Qwen3-8B, Gemma-3-12B-it and Llama-3.1-8B-Instruct in 16 bits are the main baselines, Qwen3-30B-A3B (a
  mixture of experts) in 8 bits a fourth. The candidates are 8- and 4-bit versions, smaller models of the same family,
  another family's model, a retriever that keeps only two context lines, and a one-sentence prompt fix.
  `configs/main/*.json` gives the exact repository revision, weight checksum, server build and flags of each version.
- **Serving.** llama.cpp b11541 on NVIDIA RTX 6000 Ada GPUs, the same settings for all versions.
- **Sampling.** Temperature 0.7, `top_p` 1.0, `top_k` 0, `min_p` 0, no repetition penalty, at most 384 new tokens; one
  more run at temperature 0. The seed of each request is computed from configuration, item, temperature and run.
- **Prompts.** `replaygate/tasks/prompts.py` and `languages.py`. Instructions are in the language of the item.

## Runs and pools

The sampled runs of an item are split by index. No run serves two purposes.

| Pool (name in the files) | Used for | Ours | Public datasets |
|---|---|---|---|
| suite runs (`select`) | production incidents, checking that a bug is fixed | 2 runs | 2 runs |
| gate runs (`gate`) | what a gate sees | 3 | 2 |
| reference runs (`truth`) | the reference estimate of every failure rate | 7 | 6 |

Runs collected in a second round joined the reference pool only.

**The responses are not 944,450 independent observations.** Runs of one item are correlated, and so are the languages of
one question. All intervals therefore treat items or configurations as clusters.

## Traffic weights

The default traffic is 80% English, 8% Spanish, 6% Chinese, 4% Hindi and 2% Swahili, and the tasks of a language share
its traffic equally. These shares are an assumption, not a measurement. The benchmark also runs with 95%, 60% and 20%
English.

## Grading

- The **primary grader** reads the final answer even if the response ignores the requested format. The **strict grader**
  accepts it only in the requested format; it differs on 3.7% of the responses, and the benchmark has been repeated with it.
- Only automatic grading is used: exact match for numbers, IDs and options, normalised containment for spans. The
  released code reproduces all 944,450 stored readings and grades.

**Audit of the grader (`grading_audit/v2/`).** Two language models from one provider each read 1,000 responses, drawn
from the complete bank in 92 strata (dataset, language and four layers: passes, fails, long responses without an answer
marker, and responses on which the two graders differ). The protocol, the sample and the instructions were fixed before
any judge saw a response (`PROTOCOL.md`, `FROZEN.sha256`). A judge saw the question and the response, but not the key,
the model, the configuration or the reading of the program, and reported the final answer that the response commits to.
All rates are weighted back to the bank, with 95% intervals.

| Measure | Rate |
|---|---|
| The two judges report the same final answer | 99.1% [98.2, 99.6] |
| Both judges read another answer than the program | 4.2% [3.0, 5.8] |
| Both judges arrive at another grade than the program | 2.2% [1.4, 3.5] |
| of which: the program fails a response that the judges pass | 1.8% [1.1, 3.0] |
| of which: the program passes a response that the judges fail | 0.4% [0.2, 1.2] |
| Changed grade by language (en, es, zh, hi, sw) | 1.4%, 2.6%, 2.4%, 1.7%, 3.2% |
| Changed grade by dataset (ours, Belebele, MGSM-Rev2, Global-MMLU, XQuAD) | 1.9%, 0.8%, 2.8%, 2.0%, 6.9% |
| Changed grade among responses that the program passes | 0 of 483 [0.0, 0.8] |

After the results were known, the 40 changed grades of the sample were sorted into kinds (`posthoc_categories.csv`). In
28 the response breaks the answer format: the final answer has no marker (15), a text span stands inside a longer
sentence, which the program rejects by design (8), or a marker is followed by working and the answer comes later (5).
The other 12 are defects of the program, about 0.5% of the bank:

- digits separated by spaces after the marker, such as `5 2 0`, are read as their first digit;
- a Chinese numeral inside a word, such as 一 in 一共, is read as the number 1;
- a marker line that a response uses as a heading (`####` followed by text) is read as the answer;
- a response that says that the answer cannot be determined, and mentions a number, is read as that number.

**Limits of the audit.** The program remains the only grader, and the audit changed no grade. Both judges come from one
provider, so their agreement can overstate their accuracy. No person has checked the grader. An earlier check
read 480 of the 371,600 responses that the bank held at the time: one language model that knew the key noted the intended
answer of each response, and, weighted by the kinds of response, 0.25% of the grades changed
(`grading_audit/GRADING_AUDIT.csv`). The two checks differ in population, sample, reader and blinding, so we cannot say
which of these explains the difference, and we rely on the second one. To add a judge, give it `PROMPT.md` and the packets, store its answers under
`judgments/<name>/` and run `python experiments/benchmark/grading_audit.py analyze`.

Details: `grading_audit/v2/PROTOCOL.md`, `replaygate/answers.py`.

## Generated items and how representative they are

40% of the items that are used, and 52% of the responses, belong to our generated dataset. For the 19 version pairs that were
tested on every dataset, the overall change on our items correlates with the average change on the public datasets (Pearson
0.75, Spearman 0.79) and has the same direction for 89% of the pairs. For a public dataset against the average of the
others, the Pearson correlation ranges from -0.03 (XQuAD) to 0.90 (MGSM-Rev2). `results/benchmark/transfer.csv` has all
values, and `results/benchmark/public_only.csv` the scores of the gates without our items.

## Translation quality

- The public datasets come with their own translations. We did not check them.
- The non-English templates of our benchmark were drafted with a language model by the author, who does not speak these
  languages natively. **No human speaker has audited them.** Three reviews by language models exist
  (`translation_review/`).
- The first two reviews decided which templates to leave out: 10 templates (333 items) for which at least one reviewer
  reported a change of meaning. Nine of them only adapt the currency. The third review, done after all results were
  known, found no change of meaning in any template. It changed neither the exclusions nor any result.
- `human_audit/` holds a prepared kit for a bilingual human audit.

## Reference estimates and their uncertainty

The reference estimate of a transition is the difference between the failure rates of the two versions on the reference
runs. It is an estimate, not ground truth. Of the 105 overall changes, 31 are certified regressions (above 1 point), 31 are certified absences and 43
remain uncertain. Of the 379 changes in a non-English language, 93 are certified regressions (above 2 points), 120 are
certified absences and 166 are uncertain. For the labels nearest to the thresholds we collected 24 more runs per item
(`benchmark/labels.csv`, column `source`).

## Intended use and limits

**Made for:** comparing rules and statistical tests for release decisions; studying repeated runs, replay suites,
regression to the mean and per-language changes; planning evaluation budgets.

**Not made for:** ranking the models. The samples are small, the settings are fixed, and the models may have seen the
public questions in training.

**Keep in mind:**

- The 105 transitions are built from 19 configurations of 8 checkpoints in three model families. They are not 105
  independent cases, so intervals resample configurations.
- Harmful and harmless are labels under the benchmark's thresholds, from an estimate: 43 of the 105 overall changes lie
  too close to the threshold to be certain, and only 27 transitions are harmless.
- Models have 3 to 30 billion parameters and run on one engine. Hosted models may change in other ways.
- All tasks have short answers that code can check. Open-ended generation is not covered.
- Production traffic, incidents and suites are simulated from the bank. No deployment was studied, and real teams choose
  tests in other ways.
- The grader is a program. Two language-model judges would change about 2% of its grades, and no person has checked it.
- Five languages are few, and Swahili is the only one of them that is usually called low-resource.
- A gate sees only two or three stored runs per item, so repeated units must be treated as clusters.

## Content and personal data

Our items contain no personal data: names come from a fixed list of six common given names per language, and codes, dates
and prices are random. The public datasets draw on sources such as Wikipedia and may mention public figures. Responses
were not screened for offensive content beyond the grading audit.

## Compute

The main bank took 73.5 GPU hours on RTX 6000 Ada cards (48 GB), or about 12,800 responses per GPU hour. The three later
runs per item took 14.3 more. The benchmark itself needs only a CPU: all reference gates on all tracks take one to two
minutes with 24 to 44 processes, and the complete reproduction of the paper about three minutes on 64 cores.

## Licences

| Part | Licence |
|---|---|
| Our items, templates and outcomes on them | CC BY 4.0 |
| Items and outcomes from Belebele, MGSM-Rev2, XQuAD | CC BY-SA 4.0 (share-alike, as in the sources) |
| Items and outcomes from Global-MMLU | Apache 2.0 |
| Code | Apache 2.0 |

Responses of Llama models are subject to the Llama 3.1 and Llama 3.2 Community Licenses. Built with Llama. "Llama 3.1 is
licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights Reserved.", and the same for
Llama 3.2. Gemma outputs are subject to the Gemma Terms of Use.

## Versions

Version 1.0.0 of the data is the one in release `v1.0.0` of the repository. A change of the data, of the grader or of the
reference gates gives a new version number and regenerated result files. Corrections are listed here with their date:

- 1.0.0: first numbered version. Adds the audit of the grader on 1,000 responses and the list of known defects of the
  grader above. No outcome changed.

Please report errors through the issue tracker of the repository.
