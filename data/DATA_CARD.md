# Data card: the ReplayGate outcome bank

The bank stores, for many model versions and many test items, whether repeated answers were right or wrong. It exists to
replay release decisions: to let a gate see some of the runs and to check its decision with others.

Only the model responses are real. Traffic, production failures and release decisions are replayed from the bank. No
configuration was deployed to users, and the 105 transitions are pairs of model configurations, not production releases.

| | |
|---|---|
| Responses | 944,450 graded responses (main bank), and 450,040 in the prompt track |
| Model versions | 19 configurations built from 8 open checkpoints (Qwen3, Gemma 3, Llama 3.1 and 3.2) |
| Items | 4,500 items in five datasets; 4,167 are used after the translation review (862,199 of the responses answer them) |
| Languages | English, Spanish, Chinese, Hindi, Swahili (MGSM without Hindi, XQuAD without Swahili) |
| Transitions | 105 pairs of a deployed configuration and a candidate, and 45 changes of the prompt in a track of their own; 74 of the 105 are harmful under the benchmark's thresholds (more than 1 point worse overall or 2 points in a language, by the reference runs) |
| Size | 1.2 MB as `.npz` banks, 0.25 MB as one parquet file; raw responses 240 MB (1.5 GB unpacked), a separate file of the release `v2.0.0`; those of the prompt track 44 MB (243 MB unpacked), a file of the release `v2.2.0` |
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
| `banks/bank_validation.npz` | 24 more runs per item for the labels that were least certain. The benchmark uses them only for the intervals of these labels. Two checks use them as well: labels from more runs (`label_checks.py`) and gates that draw from a larger pool (`later_runs.py`) |
| `banks/prompts_<dataset>.npz` | the prompt track: three deployed models with three new prompts each, and the smaller models whose failures fill the suites |
| `protocol/PROMPT_TRACK.md`, `protocol/PROMPT_TRACK.sha256` | the protocol of the prompt track with its predictions, and the checksums of the files that it fixes |
| `benchmark/labels.csv` | 95% intervals of the reference estimates and their class: regression, absence or uncertain |
| `benchmark/answer_first.csv` | how often each configuration gives its answer before the working, and the failure rate if that first answer is graded |
| `grading_audit/v3/`, `grading_audit/v2/` | audits of the current grader (parser v3.0) and of its predecessor (v2.2): protocol, sample, packets, judgments and results |
| `items/*.jsonl` | the item texts, prompt parts and answers, with SHA-256 manifests |
| `raw/` (separate files of the releases: [ReplayGate-raw-responses.zip](https://github.com/dineth99-bit/ReplayGate/releases/download/v2.0.0/ReplayGate-raw-responses.zip), and [ReplayGate-raw-responses-prompts.zip](https://github.com/dineth99-bit/ReplayGate/releases/download/v2.2.0/ReplayGate-raw-responses-prompts.zip) for the prompt track) | the response texts with grades, seeds and request settings |

`scripts/export_banks.py` builds the banks from the raw responses, `experiments/prompt_changes/export.py` those of the prompt track, and `scripts/export_tables.py` the open tables from
the banks. `banks/SHA256SUMS` lists checksums. A few more banks in `banks/` (`bank_ours_all*`, `bank_ours_r3*`) hold
sensitivity variants used by the analyses in `experiments/`.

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

- The **primary grader** (parser v3.0) reads the last answer that a response states, even if the response ignores the
  requested format. The **strict grader** accepts an answer only in the requested format; it differs on 4.1% of the
  responses, and the benchmark has been repeated with it.
- Only automatic grading is used: exact match for numbers, IDs and options, normalised containment for spans. The
  released code reproduces all 944,450 stored readings and grades.

**The grader of version 1.0.0 read some guesses as final answers.** The prompts ask for the working first and for the
answer in the last line, after `####`. Some responses begin with `####` and a number, then work the problem out and arrive
at another number. Parser v2.2 graded the first one. A review of version 1.0.0 found that this happens mostly in a few
versions and languages, so that it inflated some of the largest measured harms:

| 4-bit instead of 16-bit weights | Answer before the working, 16-bit | 4-bit | Harm, version 1.0.0 | Harm, version 2.0.0 | Harm as corrected by two judges |
|---|---|---|---|---|---|
| Llama-3.1-8B, Chinese, MGSM-Rev2 | 9% | 66% | 39.3 points | 16.1 points | 16.1 [7.6, 24.6] |
| Qwen3-8B, Swahili, MGSM-Rev2 | 3% | 68% | 22.8 points | 16.1 points | 12.8 [2.8, 21.6] |
| Llama-3.1-8B, Chinese, our items | 12% | 58% | 6.4 points | 1.9 points | 0.3 [-9.1, 8.9] |
| Qwen3-8B, Swahili, our items | 7% | 47% | 16.3 points | 11.1 points | 9.5 [0.1, 18.1] |

(Used items, temperature 0.7, all stored runs. The intervals combine the Wilson intervals of the rates of changed grades in 120
responses per row, so they are wide, also in the first row, where the judges changed no grade of the sample.) Parser v3.0 changed 11,643 readings (1.2%) and 6,191 grades (0.7%): 4,559 from wrong to right and 1,632 from
right to wrong. Four of the 105 transitions are no longer harmful.

That the 4-bit versions answer first so often is a finding of its own. It is limited to some pairs of model and language.
Most others hardly change, and for Qwen3-8B in Swahili on Global-MMLU the share falls from 27% to 12%
(`benchmark/answer_first.csv`). It depends on the prompts used here, which ask for the working first. And the harm that remains is real: also with the last answer, the 4-bit versions are
wrong more often there.

**Audit of the current grader (`grading_audit/v3/`).** Two language models from one provider each read 1,000 responses that
played no part in the development of parser v3.0. The protocol, the sample, the instructions and the parser itself were
fixed before any judge saw a response (`PROTOCOL.md`, `FROZEN.sha256`). A judge saw the question and the response, but not
the key, the model, the configuration or the reading of the program, and reported the final answer that the response
commits to. 520 responses, with more weight on difficult ones, estimate the rates for the complete bank. The other 480
check the four comparisons of the table above.

| Measure (share of the bank) | Rate |
|---|---|
| The two judges report the same final answer | 99.0% [96.3, 99.8] |
| Both judges read another answer than the program | 3.4% [1.6, 7.2] |
| Both judges arrive at another grade than the program | 1.5% [0.5, 4.5] |
| of which: the program fails a response that the judges pass | 1.1% [0.3, 4.0] |
| of which: the program passes a response that the judges fail | 0.3% [0.0, 2.7] |
| The same rate for parser v2.2 on the same responses (comparison added after the results were known) | 2.1% [0.8, 5.4] |

**A judge from another provider.** `judge_c`, a model of a second provider, read the same 1,000 responses with the same
instructions after these results were known. It is scored apart (`later_judges.csv`), so the table above does not change:

| Measure (share of the bank) | Rate |
|---|---|
| `judge_c` arrives at another grade than the program | 1.9% [0.7, 5.1] |
| of which: false fails, false passes | 1.6% [0.5, 4.6], 0.3% [0.0, 2.7] |
| `judge_c` gives the same grade as `judge_a`, as `judge_b` | 99.4% [96.8, 99.9], 99.4% [96.8, 99.9] |
| All three judges report the same final answer | 98.9% [96.0, 99.7] |
| All three agree with each other and arrive at another grade than the program | 1.4% [0.4, 4.4] |

In the four comparisons above, the measured harm lies inside the interval that follows from the readings of `judge_c`
(`later_judges_harm.csv`). This judge was started by hand, so it is not documented that every packet had a fresh context.

The two parsers differ only where they read another answer. In the sample there are 140 such responses. Both judges reject
the grade of parser v2.2 for 77 of them and that of parser v3.0 for 5. About half of the remaining 1.5% are XQuAD answers in
which the text span stands in a longer sentence, which the program rejects by design. Most others are long responses that
were cut off at 384 tokens before a conclusion.

**Audit of parser v2.2 (`grading_audit/v2/`).** The same procedure on another 1,000 responses, in 92 strata, for version
1.0.0: 2.2% [1.4, 3.5] of the grades change (1.8% false fails, 0.4% false passes), and the judges agree on 99.1%. This audit
reported an average over the bank and missed that the errors were concentrated in a few versions and languages. Its
responses, and a packet of 140 unclear ones (`v3/development/`), were then used to develop parser v3.0, so agreement on
them says little about new responses.

**Limits of the audits.** The program remains the only grader. The planned judges come from one provider, so their agreement
can overstate their accuracy. The later judge comes from another one, but it is a language model too. The two audits used
four models in all. No person has checked the grades. The interval of the third
audit is wide, because a few responses stand for large parts of the bank. An earlier check read 480 of the 371,600 responses
that the bank held at the time: one language model that knew the key noted the intended answer, and 0.25% of the grades
changed (`grading_audit/GRADING_AUDIT.csv`). It differs in population, sample, reader and blinding, and we do not rely on it.
To add a judge, give it `PROMPT.md` and the packets, store its answers under `v3/later_judges/judge_<name>/` and run
`python experiments/benchmark/grading_audit_v3.py analyze`.

Details: `grading_audit/v3/PROTOCOL.md`, `grading_audit/v2/PROTOCOL.md`, `replaygate/answers.py`.

## Generated items and how representative they are

40% of the items that are used, and 52% of the responses, belong to our generated dataset. For the 19 version pairs that were
tested on every dataset, the overall change on our items correlates with the average change on the public datasets (Pearson
0.76, Spearman 0.80) and has the same direction for 89% of the pairs. For a public dataset against the average of the
others, the Pearson correlation ranges from -0.05 (XQuAD) to 0.92 (MGSM-Rev2). `results/benchmark/transfer.csv` has all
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
runs. It is an estimate, not ground truth. Of the 105 overall changes, 31 are certified regressions (above 1 point), 33 are
certified absences and 41 remain uncertain. Of the 379 changes in a non-English language, 90 are certified regressions
(above 2 points), 123 are certified absences and 166 are uncertain. For the labels nearest to the thresholds we collected
24 more runs per item (`benchmark/labels.csv`, column `source`). `experiments/benchmark/labels.py` computes the intervals.

**Many labels are noisy.** 57 of the 105 transitions have a label that is certain at the 95% level (49 harmful, 8
harmless). To see how noisy the rule for harm is, we compared every configuration with itself: from the failure rates of
its items we drew two complete sets of reference runs and applied the rule to their difference. The label is then
"harmful" in 15% of the cases, although nothing changed:

| | Ours | Belebele | MGSM-Rev2 | Global-MMLU | XQuAD | All |
|---|---|---|---|---|---|---|
| A configuration against itself is labelled harmful | 3% | 9% | 21% | 16% | 27% | 15% |

For single configurations the rate goes up to 47% (`results/benchmark/label_noise.csv`). It is lower for real transitions
whose change lies far from the thresholds. Still, a part of every decision error is an error of the label and not of the
gate. The leaderboard and the score files therefore give the decision error on the certain labels as well. Those
transitions are also the easier cases, so neither number replaces the other.

**More runs.** If the 24 later runs are added to the reference runs where both versions have them (350 of the 484
changes in a language), 4 of the 105 labels change, two in each direction, and none of the four was certain. 62 labels
are then certain. 20 of the 22 harmful quantized versions stay harmful. The certain labels use a separate 95% interval
for each of up to six changes; with intervals that hold jointly, 50 labels are certain. The released labels stay as they
are (`results/benchmark/labels_30_runs.csv`, `label_checks.csv`).

## Intended use and limits

**Made for:** comparing rules and statistical tests for release decisions; studying repeated runs, replay suites,
regression to the mean and per-language changes; planning evaluation budgets.

**Not made for:** ranking the models. The samples are small, the settings are fixed, and the models may have seen the
public questions in training.

**Keep in mind:**

- The 105 transitions are built from 19 configurations of 8 checkpoints in three model families. They are not 105
  independent cases, so intervals resample configurations.
- Harmful and harmless are labels under the benchmark's thresholds, from an estimate: 41 of the 105 overall changes lie
  too close to the threshold to be certain, and only 31 transitions are harmless. 12 of these start from Qwen3-8B and only one from
  Qwen3-30B-A3B.
- The bank runs out of new responses at large budgets. The gate runs of a pair hold 10,002 different responses on our
  dataset and only 1,600 to 3,000 on a public one. At 4,000 calls, 54% to 69% of the calls of the stratified gate on a
  public dataset return a response that the gate has already seen (`results/benchmark/repeated_responses.csv`). The scores
  at 4,000 and 8,000 calls therefore describe a gate with a limited test set, not one that buys new evidence.
- A gate is tested on the same questions that define the label. `results/benchmark/unseen_questions.csv` shows how much
  the scores change if the label comes from other questions.
- Models have 3 to 30 billion parameters and run on one engine. Hosted models may change in other ways.
- All tasks have short answers that code can check. Open-ended generation is not covered.
- Production traffic, incidents and suites are simulated from the bank. No deployment was studied, and real teams choose
  tests in other ways.
- The grader is a program. Two language-model judges would change about 1.5% of its grades, and no person has checked it.
  Errors of a grader can gather in a few versions and languages, as in version 1.0.0, and an average over the bank does not
  show this.
- Five languages are few, and Swahili is the only one of them that is usually called low-resource.
- A gate sees only two or three stored runs per item, so repeated units must be treated as clusters.

## Content and personal data

Our items contain no personal data: names come from a fixed list of six common given names per language, and codes, dates
and prices are random. The public datasets draw on sources such as Wikipedia and may mention public figures. Responses
were not screened for offensive content beyond the grading audit.

## Compute

The main bank took 73.5 GPU hours on RTX 6000 Ada cards (48 GB), or about 12,800 responses per GPU hour. The three later
runs per item took 14.3 more, and the prompt track 28. The benchmark itself needs only a CPU: all reference gates on all tracks take one to two
minutes with 24 to 44 processes, and the complete reproduction of the paper about six minutes with 40.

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

A change of the data, of the grader or of the reference gates gives a new version number and regenerated result files.
Corrections are listed here with their date:

- **2.2.1 (29 December 2026): no change of the banks, the labels or the scores.** New are a second interval for the corrected harm in the audit
  of the grader (`grading_audit/v3/harm.csv`) and a test of how the results of the prompt track depend on its uncertain labels.
- **2.2.0 (29 December 2026): new banks for the prompt track, no change of the main bank.** The labels and the scores of the reference gates
  on the 105 transitions are those of 2.0.0. New are `banks/prompts_<dataset>.npz`, `protocol/`, `results/prompt_changes/` and one
  submitted gate.
- **2.1.1 (29 December 2026): no change of the banks, the labels or the scores.** New are the judgments of a third judge, from
  another provider, in the audit of the grader (`grading_audit/v3/later_judges/`).
- **2.1.0 (28 December 2026): no change of the data.** The banks, the labels and the scores of the reference gates are those of
  2.0.0. New are analyses of the labels and of the later runs, and one submitted gate.
- **2.0.0 (28 December 2026): all responses graded again with parser v3.0.** 6,191 of 944,450 grades changed (0.7%). 74
  instead of 78 transitions are harmful; the four that changed became harmless: Llama-3.1-8B from 16 to 4 bits on our items
  and from 16 to 8 bits on Global-MMLU, and the change from Llama-3.1-8B to Qwen3-8B on Belebele and on Global-MMLU. 57
  instead of 58 labels are certain. The responses, the items and the pools of runs are the same as in 1.0.0. New files:
  `banks/bank_validation.npz`, `benchmark/answer_first.csv` and `grading_audit/v3/`.
- **1.0.0 (26 December 2026):** first numbered version, graded with parser v2.2. It added the audit of that parser on 1,000
  responses. No outcome changed.

Please report errors through the issue tracker of the repository.
