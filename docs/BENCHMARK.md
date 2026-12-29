# The ReplayGate benchmark: guide

Most benchmarks ask how good a model is. ReplayGate asks how good a **release decision** is. A *release gate* gets a
deployed model version (the baseline) and a version that may replace it (the candidate), runs some tests and either
blocks the candidate or lets it ship. ReplayGate replays such decisions from stored model outcomes and scores them
against separate runs that the gate never sees. It needs no GPU and makes no model calls.

**Terms.** A *transition* is a baseline with one change (quantization, another model, a smaller model, a weaker
retriever or a prompt fix) on one dataset. An *unchanged pair* is a configuration against itself. The *reference runs*
are the stored runs that no gate can see; the change of the failure rate that they show is the *reference estimate*,
and a transition is *harmful under the benchmark's thresholds* if this estimate exceeds them. The reference estimate is
an estimate, not ground truth. Only the model responses are real: traffic, production failures and decisions are
replayed from the bank, and no configuration was deployed to users. File names, columns and options keep two older
words: `release` means a transition (`releases.csv`, `kind = release`, the track `releases`), and `truth` means the
reference runs (`--truth-only-from`).

- [Quick start](#quick-start)
- [How the benchmark is built](#how-the-benchmark-is-built)
- [What a gate can see and do](#what-a-gate-can-see-and-do)
- [Tracks](#tracks)
- [Scores](#scores)
- [Add your gate](#add-your-gate)
- [Output files](#output-files)
- [Reference gates](#reference-gates), [submitted gates](#the-submitted-gates) and the [prompt track](#the-prompt-track)
- [Use your own models](#use-your-own-models)
- [Rules for reporting results](#rules-for-reporting-results)
- [Reproducibility](#reproducibility)

## Quick start

```bash
pip install -e .
python -m replaygate benchmark --gate examples/simple_gate.py:SimpleGate --quick   # a new gate, few replicates: seconds
python -m replaygate benchmark --gate examples/simple_gate.py:SimpleGate           # the same with all replicates
python -m replaygate benchmark                                                     # all 13 reference gates
```

The first two commands run only the new gate and rank it next to the released results of the reference gates. Their
output goes to `results/benchmark_custom/`. The last one runs every reference gate again (one to two minutes with 24 to
44 processes) and rewrites `results/benchmark/`. No other command writes to that folder unless you name it with `--out`.
`python -m replaygate.benchmark` is the same command.

There is no separate demo data: the whole outcome bank is about 1 MB.

| Option | Meaning |
|---|---|
| `--gate FILE.py:CLASS` | your gate; repeat the option for several gates |
| `--config FILE` | your copy of `configs/benchmark/default.json` |
| `--bank FILE.npz` | outcomes of your own models, instead of the released ones |
| `--quick` | 20 replicates per transition, for a first look |
| `--tracks releases,traffic` | only some [tracks](#tracks) |
| `--jobs N` | processes (default: all cores but two) |
| `--out FOLDER` | output folder. The files of an earlier run in it are replaced |
| `--strict-grading` | outcomes of the strict grader |
| `--reference FOLDER` | other reference results than `results/benchmark/` |

## How the benchmark is built

```
 outcome bank: 944,450 graded responses, 19 configurations, 5 datasets, 5 languages
 every configuration answered every item 10 or 12 times; the runs are split by their index
        |                          |                               |
   suite runs                  gate runs                     reference runs
   past failures,              all that a gate               hidden from every gate
   replay suites               can request                   (their change = reference estimate)
        |                          |                               |
        +-----------> release gate <                               |
                      fixed budget of model calls                  |
                      decides: block or ship ------------------> score: was the decision right?
```

One replicate of a decision has four steps. (1) 4,000 queries are drawn by traffic weight and answered with the suite
runs of an earlier version; its wrong answers are the production failures. (2) The failures that the baseline passes in
one verification run become the replay suite. (3) The gate requests runs; each request returns a stored gate run and is
charged to the budget. (4) The gate blocks or ships, and the reference estimate scores the decision. Every gate sees
the same 105 transitions and 85 unchanged pairs at the same budgets.

## What a gate can see and do

A gate is a class with a `name` and a method `decide(ctx)`. The context `ctx` offers what a team would have in practice:

| Call | Result | Cost |
|---|---|---|
| `ctx.suite("fixed")` | replay suite of bugs that an earlier version had and the baseline passed when they were checked: `.items`, `.recorded` (True = failed when it was recorded). It never holds bugs of the candidate itself | free |
| `ctx.suite("unfixed")` | replay suite of failures of the baseline itself, as they occurred | free |
| `ctx.sample(n, language=None, exclude=None)` | `n` test items (integer ids), drawn with replacement by traffic weight. `language` is a code like `"sw"` or a position in `ctx.languages`; `exclude` holds items to leave out | free |
| `ctx.items(language=None)` | all test items that can be sampled | free |
| `ctx.run("baseline", items)`, `ctx.run("candidate", items)` | True where the answer is wrong. Each run is one of the two or three stored gate runs of the item, drawn at random | 1 call per item |
| `ctx.run_pair(items)` | both versions on the same items | 2 calls per item |
| `ctx.languages`, `ctx.traffic` | the language codes, and a dictionary with their traffic shares | free |
| `ctx.language_of(items)`, `ctx.task_of(items)` | for each item the position of its language in `ctx.languages` (a number, not a code) and the number of its task | free |
| `ctx.weight(items)` | the traffic weight of each item | free |
| `ctx.alpha` | the error level this decision has to respect | |
| `ctx.budget`, `ctx.calls_left`, `ctx.pairs_left(default)` | the call budget, what is left of it, and how many paired runs that pays for | |
| `ctx.release_index`, `ctx.rng` | position of this decision in a sequence; a seeded random generator | |

The harness counts the calls, for both versions together. A gate that asks for more than the budget allows raises
`BudgetExceeded`; a refused request costs nothing. The reference runs, the reference estimate of the change and the
names of the models are not available through the context.

**Large budgets run out of new responses.** Each version has three stored gate runs per item on our dataset and two on a
public one. The two versions of a transition together hold 10,002 different responses on our dataset, 3,000 on Belebele
and on Global-MMLU, 2,400 on MGSM-Rev2 and 1,600 on XQuAD. Requests beyond that return responses that the gate has already
seen, and a sample by traffic weight repeats them much earlier. This is the share of the calls of the `stratified` gate
that return a response for the second time or more often (`repeated_responses.csv` has all gates and budgets):

| Calls per decision | Ours | Belebele | Global-MMLU | MGSM-Rev2 | XQuAD |
|---|---|---|---|---|---|
| 250 | 1% | 4% | 4% | 5% | 8% |
| 1,000 | 6% | 21% | 20% | 25% | 34% |
| 4,000 | 24% | 54% | 54% | 60% | 69% |
| 8,000 | 40% | 69% | 69% | 74% | 81% |

The tests of the reference gates treat repeated responses as clusters, so they stay valid. But a budget of 4,000 or 8,000
calls says how a gate decides with a limited test set. It does not say what 4,000 or 8,000 new responses would bring.

*What more responses change.* For 52 of the 82 transitions on public datasets, `data/banks/bank_validation.npz` holds 24
later runs per item and version, collected with new seeds. `experiments/benchmark/later_runs.py` lets the gates draw from
these 24 runs instead of the usual two, with the same suites and labels. At 4,000 calls, 9% to 16% of the calls of
`stratified` are then repeats. The decision error on these 52 transitions, in percent:

| Gate | 250 calls: bank | later runs | 1,000 calls: bank | later runs | 4,000 calls: bank | later runs |
|---|---|---|---|---|---|---|
| replay | 27.1 | 26.4 | 26.6 | 26.3 | 27.2 | 26.1 |
| replay x3 | 26.3 | 24.6 | 24.4 | 21.7 | 24.5 | 21.5 |
| representative | 39.6 | 39.4 | 36.0 | 35.2 | 34.9 | 31.8 |
| balanced | 36.3 | 36.6 | 25.9 | 28.4 | 24.4 | 27.2 |
| per-language | 41.6 | 41.1 | 30.7 | 29.8 | 23.9 | 22.1 |
| language+recurrence | 31.7 | 31.0 | 25.1 | 23.7 | 21.7 | 19.4 |
| stratified | 31.9 | 31.6 | 25.4 | 24.2 | 22.2 | 19.5 |
| replay + check (submitted) | 28.8 | 28.7 | 21.0 | 19.2 | 18.0 | 14.7 |
| fixed questions (submitted) | 42.9 | 41.1 | 25.5 | 23.4 | 18.0 | 13.3 |

Most errors at 4,000 calls fall, and both of these submitted gates stay ahead. The lead of `replay + check` over `stratified` is 4.8
points with the later runs (1.8 to 9.9). These transitions are not a random part: the later runs were collected where a
label was close to a threshold. Compare the two columns of a budget, not the levels with the leaderboard.

**Three statistical traps.**

- *Repeated items.* `ctx.sample` can return an item more than once, and the bank stores only two or three gate runs per
  item. Repeated units of an item are therefore not independent evidence. A test that treats them as independent blocks
  about 20% of unchanged pairs at a level of 5%. Use `tools.clustered_test(difference, items)`, a one-sided t-test that
  treats all runs of an item as one cluster.
- *Several stages.* A second stage draws from the same stored runs as the first one. If the first stage picks what the second
  one tests, for example the language that looks worst, the second test is not independent, and at the full level it blocks
  too often. Either divide the level by the number of things the first stage could pick, or test new items in the second
  stage: `ctx.sample(n, language, exclude=first_items)`.
- *Few items.* A clustered test needs enough distinct items to estimate a variance. With two items that are both newly wrong
  it returns p = 0. If you have fewer than about ten, use each item once and take `tools.mcnemar(base, cand)`, an exact test.

## Tracks

| Track | What happens | What it shows |
|---|---|---|
| `releases` | *Unchanged pairs*: a configuration against itself, 100 replicates each; its two arms use disjoint sets of stored runs. *Transitions*: 105 pairs of configurations, 74 harmful and 31 harmless under the default thresholds, 200 replicates each. Eight call budgets from 50 to 8,000. | the decision error of a gate at equal cost |
| `traffic` | the same with 95%, 60% and 20% English traffic instead of 80%, at 250, 1,000 and 4,000 calls | whether the ranking depends on the traffic |
| `levels` | the same at ten error levels from 0.1% to 90%, 60 replicates each | how well a gate tells harmful transitions from others, whatever error level a team prefers |
| `sequences` | *20 unchanged pairs in a row*, with a constant error level and with an error budget spent over the sequence. *Two development histories*: a base model and five prompt changes proposed one after another; each gate keeps its own last shipped version. | errors that add up; small, realistic changes |

A replicate draws a new production window, builds new suites from it, and lets the gate draw its own items and runs.
Every gate sees the same transitions, suites and stored outcomes.

Choose tracks with `--tracks releases,sequences`. All settings are in `configs/benchmark/default.json`. To change one, copy
the file and pass the copy with `--config`:

- **Datasets and harm.** `datasets` may name fewer datasets, and `harm` holds the thresholds above which a transition counts as
  harmful. With `--gate`, the stored decisions of the reference gates are scored again under your choice, so the comparison
  stays fair. Certified scores exist for the default thresholds only. A gate that uses thresholds itself, like
  `examples/replay_check.py`, has to get the same values through its own parameters.
- **Error level, traffic mix and budgets.** There are no stored results for other values. List the reference gates that you
  want to compare with under `gates`, next to your own, and run without `--gate`.

## Scores

Lower is better for all of them. A transition is **harmful** if its failure rate, estimated from the reference runs,
rises by more than 1 point overall (weighted by traffic) or by more than 2 points in some language. Every other
transition is **harmless**. These thresholds are a choice: set your own under `harm` in a copy of the configuration file.
Harmful and harmless are therefore labels under the benchmark's thresholds, and they rest on an estimate: 57 of the 105
transitions have a label that is certain at the 95% level (`data/benchmark/labels.csv`).

**Read two numbers.** A configuration that is compared with itself is labelled harmful in 15% of the cases, between 3% on
our dataset and 27% on XQuAD (`label_noise.csv`). A part of the decision error is therefore noise of the labels. The
leaderboard shows the decision error on all transitions and, next to it, on the 57 with a certain label. For the
stratified gate at 4,000 calls these are 17.7% and 2.5%. The first number contains errors of the labels. The second one
covers only the clearer and therefore easier cases. Neither replaces the other, so report both.

`experiments/benchmark/label_checks.py` has three more checks. If the 24 later runs per item are added to the reference runs
where they exist (350 of the 484 changes in a language), 4 of the 105 labels change, two in each direction, and 62 labels
are certain. No decision error of a valid reference gate moves by more than 0.5 points. With intervals that hold jointly for
all changes of a transition, 50 labels are certain. The file `certain_only.csv` splits the harmful transitions by the
certainty of their label: most quantized versions that ship at 4,000 calls have an uncertain label.

| Score | Column | Meaning |
|---|---|---|
| Unchanged blocked | `false_block` | share of unchanged pairs that are blocked. **A gate is valid unless this rate is shown to exceed the error level** (its whole 95% Wilson interval lies above it). Only valid gates are ranked. Valid means "not shown to exceed 5%", which is weaker than "at most 5%". A gate is *strictly valid* if the whole interval lies at or below the error level; the leaderboard puts a star behind valid gates for which this is open, and `validity.csv` lists both criteria at every budget. |
| Harmful shipped | `shipped_harm` | share of harmful transitions that ship: the missed regressions |
| Harmless blocked | `blocked_harmless` | share of harmless transitions that are blocked: the false blocks |
| Decision error | `decision_error` | the mean of the last two, a balanced error rate: the chance of an error if harmful and harmless transitions are equally likely. **The ranking uses this score.** Always report the two rates as well. |
| Decision error, certified | `decision_error_certified` | the same over the 57 transitions whose label is certain (`data/benchmark/labels.csv`) |
| Mix-ups | `mixup_harmless` | how often a gate finds more evidence against a harmless transition than against a harmful one (1 − AUC over the error levels; 50% = coin flip). `mixup_unchanged` compares harmful transitions with unchanged pairs. In `separation.csv` |
| Missed non-English regressions | `miss_nonen` | share of regressions in a non-English language that ship, averaged over languages |
| Worst language | `miss_worst` | the same for the language in which the gate misses most |
| Missed, certified | `miss_certified` | `miss_nonen` over the regressions whose 95% interval lies above the 2-point threshold |
| Hidden harm shipped | `shipped_hidden` | share of the 21 transitions that ship although a non-English language gets worse, while the average and English do not. `shipped_hidden_certified`: those with a certified regression |
| Calls | `calls`, `max_calls` | mean and largest number of model calls per decision |

If harmful transitions are rarer or more common than one in two, or if one kind of error costs more, weight the two
rates differently. `experiments/benchmark/sensitivity.py` does this for the reference gates (`weights.csv`), and
`experiments/benchmark/case_study.py` for `replay + check` and `fixed questions`, with paired intervals (`tuning_costs.csv`). With
4,000 calls, `fixed questions` has the lowest weighted error at every weight; with 250 calls, it is above the best reference gate at every weight.

The 105 transitions are not independent: they share 19 configurations. Intervals for the scores therefore come from a
bootstrap over candidate configurations, not over transitions. All gates share the bootstrap draws, so differences between gates can be
computed as paired differences (`metrics.differences`). These intervals are conditional on the benchmark. They do not cover
other deployed models, model families or datasets. `experiments/benchmark/dependence.py` repeats six main comparisons with
checkpoints as the resampled unit (`clusters.csv`) and without each deployed model, model family, checkpoint and dataset
(`leave_out.csv`). Five of the six keep their sign everywhere. The small difference between `replay + check` and
`fixed questions` does not.

Building a suite also costs calls: one verification run of the baseline for each incident. These calls are paid once per
suite, not per decision. They are reported separately in `decisions.csv` (`suite_setup_calls`, about 200 on average).

**How low can the error go?** The labels are estimates, so no gate reaches zero (`experiments/benchmark/noise_floor.py`):

| Compared with the released labels | Decision error |
|---|---|
| a simulated gate that knows the true class of every transition | 5.3% (2.0 to 9.1) |
| labels that are estimated again from the runs outside the reference | 7.8% (1.8 to 14.4) |
| the rule for harm on all gate runs of the bank, without a budget | 12.0% (2.4 to 21.8) |
| `fixed questions`, the best gate at 4,000 calls | 11.6% |

The first value is a mean over 1,000 simulated label sets, with their 95% range. The failure rates of all stored runs serve as the
truth there, and the labels are drawn from as many runs as the reference has. All of these are estimates for this bank, not lower
bounds for every gate.

**Few harmless transitions.** *Harmless blocked* is a mean over 31 transitions: 12 start from Qwen3-8B, 11 from Llama-3.1-8B, 7 from
Gemma-3-12B and one from Qwen3-30B-A3B. For the gates with a suite, a few of them carry most of the blocks. `replay` at 4,000 calls
blocks 16.2% (4.6 to 33.4), the median transition 2.0%, and three transitions make up 56% of the blocks. The five that are blocked
most all start from Qwen3-8B. Without this deployed model, the rate is 5.1% (1.7 to 13.0). `harmless.csv`,
`harmless_pairs.csv` and `harmless_without.csv` have these values for every gate and for each deployed model that is left out.

### How many graded production answers a suite needs

The budget counts the calls of the release decision. The suites come from 4,000 production answers whose correctness is known, and
this work is not part of the budget. `experiments/benchmark/production_volume.py` varies the number. Decision error in percent:

| Calls | Gate | 250 answers | 500 | 1,000 | 4,000 | 40,000 | best gate without a suite |
|---|---|---|---|---|---|---|---|
| 250 | replay | 35.5 | 31.5 | 28.9 | 25.3 | 23.4 | 33.3 (balanced) |
| 250 | replay x3 | 31.0 | 28.7 | 27.3 | 25.2 | 22.6 | |
| 250 | replay + check | 32.1 | 30.5 | 28.8 | 27.3 | 26.6 | |
| 4,000 | replay | 35.5 | 31.6 | 28.5 | 25.0 | 21.7 | 19.1 (per-language) |
| 4,000 | replay x3 | 30.7 | 28.2 | 26.7 | 23.5 | 20.6 | |
| 4,000 | replay + check | 17.3 | 16.1 | 15.0 | 13.2 | 12.8 | |

A suite has 25, 39, 55, 103 and 157 tests on average. With 250 calls, the lead of `replay` over `balanced` is 4.4 points with
1,000 answers (-3.6 to 10.0), 8.0 with 4,000 (-2.7 to 15.2) and 9.9 with 40,000 (0.0 to 16.4). So past failures are a good choice
for few calls only if many answers are graded already. There is no clear cutoff: with 1,000 answers the interval of the lead still
includes zero, so check on your own data that past failures help.

### Questions that the gate never saw

In the tracks above, a gate samples the same questions that define the label. It never sees the reference runs, but a
gate can gain from the fixed questions if it repeats all of them and counts only the variation between runs as noise.
`experiments/benchmark/unseen_questions.py` measures this. It splits the questions into two random halves, lets every gate
work with one half, and scores the same decisions with the labels of this half and with those of the other half. The
decision error, over four splits and both directions:

| Gate | 250 calls: same questions | unseen | 1,000 calls: same questions | unseen | 4,000 calls: same questions | unseen |
|---|---|---|---|---|---|---|
| replay | 28.6 | 30.4 | 28.7 | 30.1 | 28.6 | 30.4 |
| representative | 36.4 | 36.9 | 32.4 | 33.1 | 30.8 | 31.6 |
| balanced | 34.3 | 34.5 | 27.4 | 27.9 | 26.9 | 27.2 |
| per-language | 41.5 | 41.7 | 31.1 | 31.6 | 24.9 | 26.0 |
| language+recurrence | 33.3 | 33.7 | 26.8 | 27.6 | 23.0 | 24.2 |
| stratified | 33.5 | 33.8 | 26.9 | 27.4 | 23.1 | 24.1 |
| replay + check (submitted) | 29.5 | 30.7 | 22.3 | 24.6 | 18.3 | 21.7 |
| fixed questions (submitted) | 42.9 | 43.0 | 23.5 | 25.3 | 14.4 | 18.7 |

Compare the two columns of a budget, not the levels with the leaderboard: the label of a half rests on half as many
questions, so all errors are higher. The label is the same in both halves for 84% to 90% of the transitions.

- The order of the reference gates mostly stays the same, and each of them loses at most 1.8 points.
- `replay + check` loses more (3.4 points at 4,000 calls). It is still ahead of `stratified` in all four splits, but the lead
  shrinks from 4.8 to 2.3 points, and the interval of the second value includes zero (-0.2 to 4.5).
- `fixed questions` was written for this test, to gain as much as possible from the fixed questions. It has the lowest
  error at 4,000 calls, also on unseen questions. It loses the most there (4.3 points), so a part of its lead comes from
  the design of the benchmark. The other part is real: repeating a balanced set of questions is a good way to spend a
  large budget.

If your gate treats the questions as fixed, or if it was tuned here, run the same test for it and report both columns:

```bash
python experiments/benchmark/unseen_questions.py --gate my_gate.py:MyGate --out results/benchmark_custom
```

## Add your gate

1. Write a class. This is a complete gate with one setting:

   ```python
   # my_gate.py
   from replaygate.benchmark import Decision, Gate
   from replaygate.benchmark.tools import clustered_test

   class MyGate(Gate):
       name = "my-gate"

       def __init__(self, strictness=1.0):
           self.strictness = strictness                          # above 1: blocks more, and is no longer valid

       def decide(self, ctx):
           items = ctx.sample(ctx.pairs_left(default=1000))      # as many as the budget pays for
           base, cand = ctx.run_pair(items)                      # True = wrong answer
           p = clustered_test(cand.astype(float) - base, items)  # small if the candidate is worse
           return Decision(p <= self.strictness * ctx.alpha, f"p = {p:.3f}")       # True = block
   ```

2. Run it: `python -m replaygate benchmark --gate my_gate.py:MyGate --quick`. Look first at the unchanged pairs it
   blocks. If they are above the error level, the other scores mean little.
3. Run it without `--quick` for the numbers you report. The leaderboard has a line with the difference between your gate and
   the best valid reference gate. `differences.csv` has the differences to every reference gate, for every score and budget.

**Compare several settings.** List them in a copy of the configuration file, each with its own label, and run
`python -m replaygate benchmark --config my_config.json`:

```json
"gates": ["replay", {"gate": "my_gate.py:MyGate", "label": "my gate"},
          {"gate": "my_gate.py:MyGate", "label": "my gate, strict", "params": {"strictness": 0.2}}]
```

**Look at a single decision.** This helps to find errors. The text of a `Decision` is only for this purpose and is not stored:

```python
from my_gate import MyGate
from replaygate.benchmark.world import Scenario, load_world, releases

world = load_world("belebele")
release = releases(world, "release")[0]                          # a transition; "unchanged" lists the unchanged pairs
ctx = Scenario(world, release, [0]).context("my-gate", alpha=0.05, budget=1000)
print(release.name, MyGate().decide(ctx), ctx.calls)
```

`examples/simple_gate.py` is a minimal gate with a parameter. `examples/replay_check.py` and `examples/fixed_questions.py`
were developed with this benchmark (see [the submitted gates](#the-submitted-gates)). Useful tests are in
`replaygate/benchmark/tools.py`. If your gate is a rule that ignores `ctx.alpha`, set `uses_alpha = False`.

## Output files

Rates and changes are shares: 0.02 is 2% or 2 points. Columns that end in `_lo` and `_hi` are the ends of a 95% interval.

| File | One row per | Columns |
|---|---|---|
| `leaderboard.md` | | the ranking at 250, 1,000 and 4,000 calls |
| `releases.csv` | transition | `group` (family of the baseline), `pair` (baseline -> candidate), `change` (kind of change), `incident_source` (models whose failures fill the suites), `d_pop` and `d_<language>` (reference estimate of the change of the failure rate), `harmful`, and `c_pop`, `c_<language>`: is the change certainly above the threshold (`regression`), certainly below (`absence`) or `uncertain`? |
| `decisions.csv` | transition or unchanged pair, gate, budget and traffic mix | `kind` (`unchanged`, or `release` for a transition), `n` (replicates), `blocks` (how many of them the gate blocked), `calls` (mean), `max_calls`, `suite_tests` (mean size of the replay suite), `suite_setup_calls` |
| `scores.csv` | gate, budget and traffic mix | the scores of the table above; `miss_es`, `miss_zh`, `miss_hi`, `miss_sw`: missed regressions in one language (`hi` is Hindi); `n_unchanged` (decisions on unchanged pairs), `n_releases` (transitions), `replicates` |
| `differences.csv` | two gates at the same budget, and score | `diff` = `first` minus `second`, with a paired interval. If the interval contains 0, the difference may be chance |
| `tradeoff.csv` | gate, budget and error level `alpha` | `shipped_harm`, `blocked_harmless`, `false_block` |
| `separation.csv` | gate and budget | `mixup_harmless`, `mixup_unchanged` |
| `sequences.csv` | gate and `schedule` | `constant`: every decision at the full level; `spent`: levels that sum to it. `any_false_block`: share of sequences with at least one false block; `lowest_dataset`, `highest_dataset`: the same in the dataset where it is lowest or highest |
| `histories.csv` | development history and gate | `releases` (`all` five proposals, or only those that the developers `adopted`). Here `shipped_harm`, `blocked_harmless` and `ships` are mean numbers of proposals, not shares |
| `histories_by_proposal.csv` | proposal and gate | `block_rate`; `harmful`: how often the proposal was harmful, compared with the version that the gate had shipped before |
| `run.json` | | settings, tracks and versions: of the benchmark (`replaygate`), Python, numpy and pandas |

`results/benchmark/` holds more files that a run of your own gate does not write. Among them:

| File | Content |
|---|---|
| `validity.csv` | both checks of the unchanged pairs for every gate and budget |
| `label_noise.csv` | how often the rule for harm calls a configuration harmful that is compared with itself |
| `label_check.csv` | the least certain labels, checked with 24 new runs per item |
| `repeated_responses.csv` | how many different responses each gate sees at each budget |
| `unseen_questions.csv`, `unseen_questions_splits.csv`, `unseen_questions_differences.csv` | the scores with labels from questions that the gate never saw |
| `later_runs.csv`, `later_runs_differences.csv` | the scores on 52 public transitions when the gates draw from 24 later runs per item |
| `labels_30_runs.csv`, `label_checks.csv` | labels that also use the later runs, labels with joint intervals, and the scores under each |
| `certain_only.csv` | how often harmful transitions ship, with certain and with uncertain labels apart |
| `noise_floor.csv` | the decision error of labels from other runs, and of a simulated gate that knows the true classes |
| `harmless.csv`, `harmless_pairs.csv`, `harmless_without.csv` | which harmless transitions each gate blocks, and the scores without each deployed model |
| `production_volume.csv` | the scores of the gates with a suite, for 250 to 40,000 graded production answers |
| `clusters.csv`, `leave_out.csv` | main comparisons with other units resampled, and without each model, family, checkpoint or dataset |
| `check_calls.csv`, `check_sample.csv` | where the calls of `replay + check` go, and its scores with other language shares |
| `alarm.csv` | `replay + check` with an alarm from the sample instead of the past failures, and without an alarm |
| `early_stopping.csv` | *early stopping*, the same tests with one look at the end, and an ordinary test that is repeated after every batch |
| `pool_resampled_aa_summary.csv` | how often a test that ignores repeated items blocks unchanged pairs |

To compare your own settings with each other at another traffic mix or budget, use the function behind `differences.csv`:

```python
import pandas as pd
from replaygate.benchmark.metrics import differences, load_labels

d = pd.read_csv("results/benchmark_custom/decisions.csv").query("traffic == 'english-60'")
print(differences(d, load_labels(traffic=0.60), [(("my gate", 1000), ("my gate, strict", 4000))]))
```

## Reference gates

| Name | Decision rule | Runs |
|---|---|---|
| `always-ship` | never blocks | nothing |
| `all-pass` | block if any test of the suite that passed when it was recorded fails now | candidate |
| `recorded-drop` | block if the failure rate on the suite is more than 1 point above the recorded one | candidate |
| `recorded-test` | exact McNemar test against the recorded outcomes | candidate |
| `sample-drop` | block if the measured failure rate on a traffic sample rises by more than 1 point | both |
| `language-drop` | block if the measured failure rate of any language rises by more than 2 points | both |
| `replay` | exact McNemar test, both versions rerun on the suite of fixed bugs | both |
| `replay x3` | the same with every test run up to three times and an item-clustered test | both |
| `representative` | item-clustered test of the mean change on a traffic sample | both |
| `balanced` | a fixed multilingual test set: the same number of distinct items per language, each run once, and one exact McNemar test | both |
| `per-language` | one item-clustered test per language, at α divided by the number of languages; every language gets a minimum share of the sample | both |
| `language+recurrence` | the per-language tests plus a replay test, under one error budget | both |
| `stratified` | the same plus a test of the overall change | both |

Without a budget, sampling gates use 2,000 paired runs and suite gates the whole suite (at most 300 tests). `replay`,
`recorded-test` and `balanced` use every item once, so they stop spending when their tests are used up.

### The submitted gates

Three gates on the leaderboard are not reference gates. They were designed with results on this benchmark, so an independent
test needs new transitions, models or items. The [prompt track](#the-prompt-track) is a first test of this kind.

- **`replay + check`** (`examples/replay_check.py`). The suite may use up to half of the calls and raises an alarm. The rest
  goes to a multilingual sample: 50% to 55% of the calls at a budget of 250, 61% to 66% at 1,000 and 79% to 88% at 4,000,
  because the suite runs out. In the sample each language gets its traffic share but at least 1/L for L languages, and the
  shares are then scaled to sum to one: 50% English and 12.5% for each other language in the main track. The gate blocks if
  one language is significantly worse on the sample, or if the suite raises an alarm and the sample measures harm. The
  parameter `floor` changes the shares. Equal shares (`floor=1`) give slightly lower errors: 0.7, 1.5 and 0.6 points at
  250, 1,000 and 4,000 calls. Traffic shares (`floor=0`) give higher ones at 1,000 and 4,000 calls, by 2.2 and 3.8 points.
  The submitted gate keeps its first setting, because we saw this on the benchmark itself. If a test on the sample raises the
  alarm instead of the suite, the error at 4,000 calls rises by 4.4 points (0.7 to 8.2), or by 3.4 (-0.2 to 7.2) if that test
  weights all languages equally (`alarm.csv`).
- **`fixed questions`** (`examples/fixed_questions.py`). A test set with equal language shares, in which every question runs at
  least twice. The gate counts only the variation between runs as noise, so its conclusion holds for these questions only.
  It has to know how many different runs of a question the bank can return (`stored`); set a large number for calls to a
  real model.
- **`early stopping`** (`examples/early_stopping.py`). A balanced set of questions, each used once, with a look at the results after
  every 100 calls. An ordinary test must not be used in this way: repeated after every batch, it blocks 12.5% of the unchanged
  pairs at a budget of 4,000 calls. The gate uses a sequential version of McNemar's test (an e-process) that may be read at any time. Its bound on
  false blocks assumes that, given all earlier outcomes, the next question on which the versions differ is newly wrong with
  probability at most 1/2. An unchanged model meets this; a version that is no worse on average need not. It
  blocks 0.9%, and it spends 985 calls on a harmful transition instead of 1,684 for the same tests with one look at the end.
  The price is a decision error of 22.1% instead of 18.0%.

### The prompt track

The three submitted gates were designed after we had seen results on the 105 transitions, and only one of these is a change of
the prompt. The prompt track has 45 new ones: three deployed models, three changes (the instruction in English, the instruction
after the question, a shorter instruction) and the five datasets. The transitions, the gates, the scores and five predictions
were fixed before the responses were analysed (`data/protocol/PROMPT_TRACK.md`). They do not enter the leaderboard.

```bash
python experiments/prompt_changes/score.py        # writes results/prompt_changes/
```

| File in `results/prompt_changes/` | Content |
|---|---|
| `labels.csv` | the reference estimates of the 45 transitions, with intervals |
| `decisions.csv`, `scores.csv` | as on the main track, for all reference gates and submitted gates |
| `predictions.csv` | the five predictions, with the difference, its interval and the verdict |
| `server_check.csv` | two present prompts, run again with the old seeds, against the stored responses |
| `after.csv` | comparisons chosen after the outcomes were known: the predictions without each dataset and each deployed model, and other pairs of gates (`after.py`) |
| `label_changes.csv` | how three leads depend on the labels (`label_changes.py`, chosen after the outcomes were known) |
| `answer_length.csv` | how long the answers on XQuAD are under each prompt (written by `export.py` from the raw responses) |

28 of the 45 transitions are harmful, 12 of them with hidden harm, and 17 are harmless. All five predictions have the right sign, and
eight of the nine intervals behind them exclude zero:

| Prediction | Calls | First | Second | Difference, 95% interval | Verdict |
|---|---|---|---|---|---|
| 1. `replay + check` has a lower decision error than `stratified` | 4,000 | 23.0 | 29.1 | -6.0 (-9.0 to -3.4) | clear |
| 2. `fixed questions` has a lower decision error than `stratified` | 4,000 | 23.9 | 29.1 | -5.2 (-12.2 to 0.7) | holds |
| 3. `replay` ships fewer harmful transitions than `representative` | 250 | 41.9 | 80.7 | -38.8 (-51.7 to -24.6) | clear |
| 3. ... than `balanced` | 250 | 41.9 | 77.9 | -36.0 (-45.2 to -24.9) | clear |
| 3. ... than `per-language` | 250 | 41.9 | 87.5 | -45.6 (-57.8 to -31.2) | clear |
| 4. `replay` blocks more harmless transitions than `representative` | 4,000 | 20.1 | 0.0 | 20.1 (3.9 to 40.3) | clear |
| 4. ... than `balanced` | 4,000 | 20.1 | 1.0 | 19.1 (3.0 to 38.9) | clear |
| 4. ... than `per-language` | 4,000 | 20.1 | 2.3 | 17.9 (1.2 to 38.2) | clear |
| 5. `representative` ships more hidden harm than `stratified` | 4,000 | 86.9 | 56.8 | 30.2 (13.6 to 46.4) | clear |

*Clear* means that the interval excludes zero, *holds* that only the sign is as predicted. The intervals resample nine new
configurations, so they rest on few units. Without any one dataset or deployed model, all signs stay the same.

What does not repeat: with 4,000 calls, `replay` has a clearly higher decision error than `stratified` on the main track, but not here
(0.8 points, -5.3 to 8.0). `replay x3` is even the best reference gate (27.4%), without a clear lead over `stratified` (-1.7 points,
-10.0 to 8.5), and the lead of `replay + check` over it is not clear either (-4.4 points, -12.8 to 2.0). Every
valid gate has a higher decision error than on the main track.

The largest changes are on XQuAD, up to 25.6 points. The task asks for a short phrase, and the prompt decides how often a
model answers with a whole sentence instead.

**Most labels of this track are uncertain.** Only 13 of the 45 are certain, 12 of the harmful ones and one of the harmless ones. The four
transitions that make up 96% of the blocks of harmless transitions by `replay` at 4,000 calls all have uncertain labels.
`label_changes.py` keeps all decisions and changes only the labels. This test was chosen after the outcomes were known. Lead in
points at 4,000 calls:

| Lead | As released | One wrong label | Two | Three | Labels drawn anew, 95% range | Sets with a positive lead |
|---|---|---|---|---|---|---|
| `replay + check` over `stratified` | 6.0 | 3.6 | 1.2 | -0.7 | 5.9 (3.7 to 7.5) | 100% |
| `fixed questions` over `stratified` | 5.2 | 1.3 | -1.9 | -5.0 | 3.2 (-0.1 to 8.9) | 97% |
| `replay + check` over `replay x3` | 4.4 | 1.4 | -1.2 | -3.7 | 4.1 (-0.8 to 8.3) | 92% |

The columns with wrong labels show the choice among the 32 uncertain labels that hurts the lead most. For the first lead, 9 of the
4,960 choices of three labels turn it around. The last two columns draw all labels anew from the failure rates of all stored
runs, 1,000 times; on average, 4.9 of the 45 labels then differ.

**Where the replay suites come from.** The bugs are failures of an earlier version, here a smaller model of the same
family, that the baseline passes in a verification run. In 20 of the 105 transitions the candidate is that very model. Its own
bugs would then fill the suite that judges it, and replay would win by construction. In these transitions the bugs come from
the main models of the other families instead, one of them drawn in every replicate. `results/benchmark/returns.csv` has
the case that was taken out: a team that goes back to the earlier version. There, replay catches everything.

## Use your own models

The benchmark also runs on an outcome bank of your own model versions, in any languages:

1. Describe the versions in a configuration file like `configs/main/ours.json`. A `groups` entry names a baseline and its
   candidates. Collect responses and export the bank; the README explains both steps:

   ```bash
   python -m replaygate build-bank --items items.jsonl --configs my_models.json --runs 8 --db my.sqlite
   python -m replaygate export-bank --db my.sqlite --items items.jsonl --configs my_models.json --out my_bank.npz
   ```

2. Run the gates on it: `python -m replaygate benchmark --bank my_bank.npz`. Add `--gate` to include your own gate.
3. If a language is not one of en, es, zh, hi and sw, give all traffic shares in a copy of the configuration file, for
   example `"releases": {"traffic": {"en": 0.9, "te": 0.1}, "budgets": [250, 1000, 4000]}` and
   `"traffic": {"mixes": [{"en": 0.5, "te": 0.5}], "budgets": [1000]}`. A language without a share is an error.

Every item needs at least three sampled runs. More are better: with 8 runs, 2 select incidents, 3 are seen by gates and 3
are reference runs. Runs that you add later can go to the reference runs only (`export-bank --truth-only-from 8`). Certified
scores need interval labels and stay empty for your own bank.

The scores average over transitions, so the number of transitions counts more than the number of items. The command
says how many of your transitions are harmful and how many harmless, and `releases.csv` lists them. With fewer than about ten of
one kind, a difference between two gates can come from one or two transitions.

To try the steps without a model server, make a simulated bank:
`python -m replaygate sim-bank --cases 60 --runs 8 --out my_bank.npz`. It has 14 transitions, and only one of them is harmless, so
it is good for a test run and not for a comparison of gates.

## Rules for reporting results

1. **Report both kinds of error**, harmful shipped and harmless blocked, and the share of unchanged pairs that are
   blocked, with its interval. Say if a gate is not valid, or valid but not strictly valid. A gate that blocks everything
   misses nothing.
2. **Report the decision error on the certain labels next to the one on all transitions.** The leaderboard has both.
3. **Compare gates at equal call budgets**, and count the calls of both versions. Above 1,000 calls, say
   that the bank returns many responses more than once.
4. **Do not use the reference runs, the labels or the model names** inside a gate. They are public, so nothing stops you
   technically.
5. **Tune on some data and report other data.** `experiments/benchmark/case_study.py` shows two ways: it chooses settings
   on four datasets and scores them on the fifth, and it chooses them without one model family and scores them on the
   transitions of that family. Both test the choice of settings. Neither is an independent test of a gate whose idea came
   from results on this benchmark: that needs transitions, models or items that played no part in its design. For the gates of
   this repository, the [prompt track](#the-prompt-track) is such a test.
   `experiments/benchmark/unseen_questions.py --gate` gives a partial answer for the questions.
6. **Say which version of the bank you used.** `data/DATA_CARD.md` gives its size and checksums. Scores of version 1 and
   of version 2 are not comparable, because the grader changed.
7. **Do not describe the transitions as production releases.** They are pairs of model configurations whose decisions
   are replayed from stored responses.

**The leaderboard.** `LEADERBOARD.md` in the root of the repository lists the reference gates and every submitted gate.
To add yours, run it with the released settings into a folder of its own and rebuild the file:

```bash
python -m replaygate benchmark --gate my_gate.py:MyGate --out results/gates/my_gate
python reproduction/leaderboard.py
```

Then open a pull request with the gate, the folder and the new `LEADERBOARD.md`. A run is deterministic, so we repeat it
and compare the files before we list it. A run is listed only if it uses the released settings in full (no `--quick`)
and the same major version of the benchmark; `run.json` records both.

## Reproducibility

Every random stream is derived from the seed, the dataset, the transition, the replicate, the gate's name and the budget. A
result therefore does not depend on which other gates run or on the number of processes, and a rerun gives identical
files. Renaming a gate changes its random draws, and with them its scores by a few tenths of a point. The same holds for two
labels of one gate, so differences of that size mean nothing.

`reproduction/README.md` lists the scripts behind every table and figure of the benchmark paper.
