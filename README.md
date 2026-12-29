<h1 align="center">ReplayGate</h1>

<p align="center">
  <b>A benchmark for reliable multilingual LLM release decisions</b>
</p>

<p align="center">
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-2.2.1-blue" alt="Version 2.2.1"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-blue" alt="Python 3.10 or later"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/code-Apache--2.0-green" alt="Code licence: Apache 2.0"></a>
  <a href="#licences"><img src="https://img.shields.io/badge/data-CC%20BY%204.0%20%7C%20CC%20BY--SA%204.0%20%7C%20Apache--2.0-green" alt="Data licences: CC BY 4.0, CC BY-SA 4.0 and Apache 2.0"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/GPU-not%20needed-brightgreen" alt="No GPU needed"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#leaderboard">Leaderboard</a> ·
  <a href="#key-findings">Key findings</a> ·
  <a href="docs/BENCHMARK.md">Guide</a> ·
  <a href="data/DATA_CARD.md">Data card</a> ·
  <a href="#reproduce-the-paper">Reproduction</a> ·
  <a href="#citation">Citation</a>
</p>

When a team updates an LLM, a *release gate* compares the deployed version with the candidate and either blocks the
candidate or lets it ship. Most benchmarks measure how good a model is. **ReplayGate measures how reliable that decision
is.**

<p align="center">
  <img src="reproduction/generated/fig_overview.png" width="100%"
       alt="Three panels. Left: when a 4-bit version replaces a 16-bit version, the failure rate falls by 4.0 points for all users and rises by 12.0 points in Swahili. Middle: an outcome bank of 944,450 graded responses is split into suite runs, gate runs and reference runs; a release gate with a fixed budget of model calls decides to ship or to block, and the reference runs score the decision. Right: the share of 200 replays in which four gates block this update with 1,000 calls: representative 0%, replay x3 7%, balanced test set 21%, per language 49%.">
</p>

<p align="center"><sub>
  <b>(a)</b> One transition in the bank: a 4-bit version of Qwen3-8B replaces the 16-bit version. The failure rate falls
  on average and rises by 12.0 points in Swahili.
  <b>(b)</b> ReplayGate replays the decision: a gate decides within a fixed budget of model calls, and runs that it cannot
  request score its decision.
  <b>(c)</b> Four gates decide on this transition, each 200 times with 1,000 calls.
</sub></p>

ReplayGate replays release decisions from **944,450 stored and graded responses** of 19 model configurations on five
datasets in five languages (English, Spanish, Chinese, Hindi, Swahili). The stored runs are split into three disjoint
pools: one builds the regression suites, one is all that a gate may request, and one gives the reference estimate of what
a change does to users. Every decision is therefore scored against runs that the gate could not see, and all gates work
under the same budget of model calls. A run takes seconds to minutes on a CPU. It needs no GPU, no model server and no
download.

| | In version 2.2.1 |
|---|---|
| **Decisions** | 105 transitions between model configurations and 85 unchanged pairs. Every gate decides 200 times on each transition and 100 times on each unchanged pair |
| **Kinds of change** | quantization (40), another model (35), a smaller model (20), weaker retrieval (9), a prompt fix (1) |
| **Labels** | 74 transitions are harmful and 31 are harmless under the benchmark's thresholds. 21 of the harmful ones harm only users of a non-English language. 57 of the 105 labels are certain at the 95% level |
| **Gates** | 13 reference gates, all with the same hard budget of model calls (eight budgets from 50 to 8,000) and the same error level (5%). Seven run a fair test and are valid, five block many unchanged models, and one always ships. Three more gates are submitted |
| **Scores** | harmful transitions that ship, harmless transitions that are blocked, unchanged pairs that are blocked, misses per language and cost, with 95% intervals |
| **Outputs** | a [leaderboard](LEADERBOARD.md), open tables in parquet and CSV, and one script that regenerates every result |

> **Terms.** A *transition* is a change from one stored model configuration to another, for example from 16-bit to 4-bit
> weights. Only the model responses are real: traffic, past failures and decisions are replayed from the bank, and no
> configuration was deployed to users. Whether a transition is *harmful* is an estimate from the reference runs under the
> benchmark's thresholds, not ground truth. File, column and option names keep two older words: `release` means a
> transition and `truth` means the reference runs.

## Contents

- [Quick start](#quick-start)
- [Write your own gate](#write-your-own-gate)
- [Leaderboard](#leaderboard)
- [Key findings](#key-findings)
- [How the benchmark works](#how-the-benchmark-works)
- [Data and models](#data-and-models)
- [Reproduce the paper](#reproduce-the-paper)
- [Repository layout](#repository-layout)
- [Scope and limits](#scope-and-limits)
- [Versions and tests](#versions-and-tests)
- [Citation](#citation)
- [Licences](#licences)
- [Contributing and contact](#contributing-and-contact)
- [Acknowledgements](#acknowledgements)

## Quick start

```bash
git clone https://github.com/dineth99-bit/ReplayGate.git
cd ReplayGate
python -m venv .venv && source .venv/bin/activate
pip install -e .          # Python 3.10 or later
python -m replaygate benchmark --gate examples/simple_gate.py:SimpleGate --quick
```

The last command runs an example gate on every transition and unchanged pair and ranks it next to the 13 reference
gates. It takes about 8 seconds with eight processes (`--quick` uses 20 replays per transition; without it the run takes
about half a minute). The command prints one table for each of three budgets and writes its files to
`results/benchmark_custom/`. A shortened example:

```text
## At most 1,000 model calls per decision

| Rank | Gate | Decision error | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked | ...
| 1 | balanced | 22.0 [15.0, 29.7] | 11.0 | 42.9 | 1.2 | 3.8 [3.4, 4.2] | ...
| 2 | stratified | 22.5 [14.0, 32.6] | 8.8 | 37.1 | 8.0 | 1.9 [1.6, 2.2] | ...
  ...
| 7 | simple-gate (yours) | 27.6 [20.4, 34.6] | 18.3 | 55.3 | 0.0 | 3.9 [3.1, 5.0] | ...
  ...

simple-gate (yours) minus balanced, the best valid reference gate: +5.6 points [1.8, 8.9].
```

| To do this | Read |
|---|---|
| write a gate, understand the tracks and scores, use your own models | [docs/BENCHMARK.md](docs/BENCHMARK.md) |
| see the ranking of all gates at three budgets, and add yours | [LEADERBOARD.md](LEADERBOARD.md) |
| know where the data come from, their licences and limits | [data/DATA_CARD.md](data/DATA_CARD.md) |
| use the outcomes without this package | [data/tables/](data/tables/) (parquet and CSV) |
| reproduce the benchmark paper | [reproduction/README.md](reproduction/README.md) |
| reproduce the study behind the benchmark | [docs/STUDY.md](docs/STUDY.md) |
| see what changed between versions | [CHANGELOG.md](CHANGELOG.md) |

## Write your own gate

A gate is a class with one method. It gets a context with a budget of model calls, requests stored runs of the deployed
version and of the candidate, and returns `True` to block the candidate:

```python
from replaygate.benchmark import Gate
from replaygate.benchmark.tools import clustered_test

class MyGate(Gate):
    name = "my-gate"

    def decide(self, ctx):
        items = ctx.sample(ctx.pairs_left(default=1000))     # test items, drawn like user traffic
        base, cand = ctx.run_pair(items)                     # True = wrong answer; the calls are counted
        worse = cand.astype(float) - base
        return clustered_test(worse, items) <= ctx.alpha     # True = block the candidate
```

```bash
python -m replaygate benchmark --gate my_gate.py:MyGate --quick      # a first look
python -m replaygate benchmark --gate my_gate.py:MyGate              # the numbers to report
```

The context offers what a team would have in practice:

| Call | Result | Cost |
|---|---|---|
| `ctx.sample(n, language=None)` | `n` test items, drawn with replacement by traffic weight | free |
| `ctx.run_pair(items)` | for both versions, whether each answer is wrong | 2 calls per item |
| `ctx.run("candidate", items)` | the same for one version | 1 call per item |
| `ctx.suite("fixed")` | the replay suite: past failures that the deployed version passed when they were checked | free |
| `ctx.alpha`, `ctx.budget`, `ctx.pairs_left(default)` | the error level to respect, the call budget, and how many paired runs are left | free |

The harness counts the calls and stops a gate that asks for more than its budget. The reference runs, the reference
estimates and the names of the models are not available through the context. The [guide](docs/BENCHMARK.md) has the full
interface, three statistical traps to avoid, and the steps to run the benchmark on your own models.

## Leaderboard

Benchmark version 2.2.1, error level 5%, 80% English traffic. All rates are in percent, and lower is better. The last
four columns are at 4,000 model calls per decision.

| Gate | Decision error, 250 calls | 1,000 calls | 4,000 calls | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked |
|---|---|---|---|---|---|---|---|
| fixed questions (submitted) | 43.5 | 23.9 | **11.6** | 1.6 | 21.9 | 1.4 | 3.5 |
| replay + check (submitted) | 27.3 | **18.6** | 13.2 | 1.5 | 22.1 | 4.3 | 3.4 |
| stratified | 31.4 | 22.5 | 17.7 | 2.5 | 27.3 | 8.1 | 3.0 |
| language+recurrence | 31.3 | 22.8 | 17.9 | 2.5 | 26.1 | 9.8 | 3.6 |
| per-language | 39.8 | 27.0 | 19.1 | 5.1 | 36.1 | 2.0 | 4.0 |
| balanced | 33.3 | 22.0 | 19.5 | 7.5 | 37.9 | 1.1 | 3.7 |
| early stopping (submitted) | 41.6 | 26.5 | 22.1 | 8.5 | 43.6 | 0.6 | 0.9 |
| replay x3 | **25.2** | 23.6 | 23.5 | 7.6 | 26.6 | 20.4 | 4.7 |
| replay | 25.3 | 24.7 | 25.0 | 10.8 | 33.8 | 16.2 | 2.3 |
| representative | 34.1 | 28.4 | 26.0 | 15.8 | 51.7 | 0.3 | 4.6 |
| always-ship | 50.0 | 50.0 | 50.0 | 50.0 | 100.0 | 0.0 | 0.0 |
| sample-drop (not valid) | 25.7 | 22.1 | 20.8 | 12.7 | 34.7 | 6.9 | 20.8 |
| language-drop (not valid) | 33.2 | 27.9 | 21.9 | 19.7 | 3.0 | 40.7 | 56.4 |
| recorded-test (not valid) | 47.6 | 47.6 | 47.5 | 48.8 | 0.0 | 95.0 | 83.9 |
| recorded-drop (not valid) | 50.0 | 50.0 | 50.0 | 50.0 | 0.0 | 100.0 | 99.2 |
| all-pass (not valid) | 50.0 | 50.0 | 50.0 | 50.0 | 0.0 | 100.0 | 99.3 |

- **Decision error** is the mean of two rates, a balanced error rate: harmful transitions that ship (missed regressions)
  and harmless transitions that are blocked (false blocks). A gate that always ships and a gate that always blocks both
  score 50%. Bold marks the lowest decision error of a valid gate at each budget.
- **On certain labels** is the decision error over the 57 transitions whose label is certain at the 95% level. Many labels
  near the thresholds are noisy: the rule for harm calls a model that is compared with itself harmful in 15% of the
  cases. The decision error on all transitions contains these errors of the labels, while the certain transitions are
  the easier cases. Read the two numbers together.
- **Valid** gates are ranked. A gate is valid unless it is shown to block unchanged pairs more often than the error
  level. Valid therefore means "not shown to exceed 5%", which is weaker than "shown to stay within 5%". The paper
  says *empirically valid*: it is a result on the unchanged pairs of this bank, not a guarantee for other models or
  traffic. Under the stricter reading, replay x3 fails at 4 of 8 budgets and representative at 5, and the best
  reference gate changes at one budget (500 calls). `results/benchmark/validity.csv` has both checks for every gate
  and budget.
- **Submitted** marks a gate that is not a reference gate. All three are from the paper's case study and were designed with
  this benchmark: *replay + check* ([examples/replay_check.py](examples/replay_check.py)), *fixed questions*
  ([examples/fixed_questions.py](examples/fixed_questions.py)) and *early stopping*
  ([examples/early_stopping.py](examples/early_stopping.py)). This is their decision error minus that of the best valid
  reference gate at the same budget, in points with a paired 95% interval. The first two do not clearly differ from each
  other at 4,000 calls (-1.5 points, -4.5 to 1.0). *early stopping* has a higher error because it may stop at any time; it
  is there to save calls.

  | | 250 calls | 1,000 calls | 4,000 calls |
  |---|---|---|---|
  | *replay + check* | +2.1 (-3.3 to 6.4) | -3.5 (-7.8 to 2.8) | **-4.5 (-8.4 to -1.4)** |
  | *fixed questions* | **+18.3 (7.5 to 27.1)** | +1.9 (-1.3 to 6.1) | **-6.0 (-12.1 to -1.5)** |
  | *early stopping* | **+16.4 (5.2 to 24.5)** | **+4.4 (0.9 to 8.8)** | +4.4 (-1.7 to 9.6) |
- **Even a perfect gate does not reach zero.** The labels are estimates. In a simulation that takes the failure rates of all
  stored runs as the truth, a gate that knows the true classes has a mean decision error of 5.3% (95% range 2.0 to 9.1). This
  is an estimate, not a lower bound for every gate. Labels that are estimated a second time from other runs disagree with the
  released ones like a gate with an error of 7.8% (1.8 to 14.4). The best gate reaches 11.6%
  (`results/benchmark/noise_floor.csv`).
- **Large budgets repeat responses.** On the public datasets, a pair of versions has only 1,600 to 3,000 different stored
  responses that a gate can see. At 4,000 calls more than half of the calls of `stratified` return a response that it has
  already seen. With 24 later runs per item instead of two, which exist for 52 of the 82 public transitions, most errors
  fall by one to five points, and *replay + check* and *fixed questions* stay ahead. The
  [guide](docs/BENCHMARK.md#what-a-gate-can-see-and-do) has the tables.
- **Same questions.** A gate is tested on the questions that also define the label. If the labels come from other
  questions, the order of the gates mostly stays the same, but the lead of *replay + check* over `stratified` at 4,000
  calls falls from 4.8 to 2.3 points (-0.2 to 4.5) and is no longer clear. *fixed questions* loses the most (4.3 points)
  but keeps the lowest error. The [guide](docs/BENCHMARK.md#questions-that-the-gate-never-saw) has the full table and a
  command for your own gate.

[LEADERBOARD.md](LEADERBOARD.md) has the complete tables: ranks at each budget, 95% intervals, mix-ups, missed
regressions in non-English languages and the mean number of calls.

**Add your gate.** Run it with the released settings, rebuild the leaderboard, and open a pull request with the gate
file, the result folder and the new `LEADERBOARD.md`. A run is deterministic, so we repeat it and list the gate if the
files agree.

```bash
python -m replaygate benchmark --gate my_gate.py:MyGate --out results/gates/my_gate
python reproduction/leaderboard.py
```

## Key findings

- **Rules without a statistical test, and tests against recorded outcomes, are not usable.** The rule that every past
  failure must stay fixed blocks 99% of the unchanged pairs. The five gates of these kinds block 19% to 99% of them,
  depending on the gate and the budget.
- **A suite of past failures reacts to change, harmful or not.** With 250 calls a replay gate has the lowest decision
  error. But replay gates block 16% to 21% of the harmless transitions at every budget from 250 calls on, because their
  tests were chosen among the items that the deployed version passes. More calls do not change this. The suite does
  carry information about harm: it puts a harmful and a harmless transition in the right order in 83% of the pairs. The
  tests per language reach 92% with 4,000 calls.
- **How many harmless transitions replay blocks depends on the deployed model.** The average of 16.2% at 4,000 calls has a
  wide interval (4.6 to 33.4), the median transition is blocked in 2.0% of its replays, and three of the 31 transitions make
  up 56% of the blocks. The five that are blocked most all start from Qwen3-8B. Without this deployed model, `replay` blocks
  5.1% (1.7 to 13.0) of the harmless transitions, still 3.5 points more than `stratified` (0.6 to 10.1), but its decision
  error at 4,000 calls is then no longer clearly higher (2.6 points, -1.2 to 5.9). `results/benchmark/harmless*.csv`
- **Replay needs many graded production answers.** The suites come from 4,000 production answers whose correctness is known.
  With 250 of them, `replay` at 250 calls is no better than `balanced`, which needs no past failures (35.5% against 33.3%).
  With 1,000 it is 4.4 points better (-3.6 to 10.0), with 4,000 8.0 (-2.7 to 15.2) and with 40,000 9.9 (0.0 to 16.4). So try
  past failures if you already grade many production answers, and check on your own data that they help.
  *replay + check* at 4,000 calls is clearly ahead of every gate without a suite from 500 answers on.
  `results/benchmark/production_volume.csv`
- **The best reference gate depends on the budget.** With 250 calls the two replay gates are best (25.2% and 25.3%).
  With 1,000 calls it is `balanced`, a test set with equal shares per language (22.0%). With 4,000 calls it is
  `stratified`, which has a test for each language (17.7%).
- **The average hides harm.** 21 of the 74 harmful transitions harm only users of a non-English language. A sample of
  average traffic ships nearly all of them (99.6% with 4,000 calls). In 9 of the 21 a non-English language certainly gets
  worse. The traffic sample ships all of these, and the valid gates with a test per language ship 5% to 8%.
- **Quantization is the hard case, because its harm is small.** With 4,000 calls the valid reference gates still ship 51%
  to 81% of the 22 harmful quantized versions. Only 6 of these 22 labels are certain. The gates with a test per language
  ship 6% to 14% of these six and 81% to 92% of the other 16. With 24 later runs per item, 20 of the 22 stay harmful.
- **4-bit weights can make a model answer before it works the problem out.** The prompts ask for the working first.
  Llama-3.1-8B gives its answer first in 9% of the Chinese maths questions with 16-bit weights and in 66% with 4-bit
  weights. For Qwen3-8B in Swahili it is 3% and 68%. Most other pairs of model and language hardly change, and in some
  the share falls. A grader that reads the first answer measures much more harm than there is (39 instead of 16 points in
  the first case), as the grader of version 1.0.0 did.
- **Case study: gates designed with the benchmark.** In *replay + check*, a replay suite raises the alarm and a
  multilingual sample has to confirm the harm. With 4,000 calls and settings that are chosen on four datasets and scored
  on the fifth, the decision error falls from 18.0% to 13.2% (paired difference 4.8 points, 95% interval 1.5 to 8.8),
  and by 4.0 points (1.0 to 7.7) when a whole model family is held out. *fixed questions* uses no past failures: it
  repeats a test set with equal language shares and counts only the variation between runs as noise. It has the lowest
  error with 4,000 calls (11.6%), and with 250 the highest of all valid gates that run a test (43.5%). So no single
  design wins at every budget. Both ideas came from results on all five datasets, so the hold-outs test settings, not
  ideas.
- **The past failures matter in *replay + check*.** If a test on the sample raises the alarm instead, the decision error at
  4,000 calls rises from 13.2% to 17.6% (4.4 points, 0.7 to 8.2). With equal weights for all languages in that test the rise
  is 3.4 points and no longer clear (-0.2 to 7.2). `results/benchmark/alarm.csv`
- **Looking early needs its own test.** A team that repeats an ordinary test after every 100 calls and stops at the first
  significant result blocks 12.5% of the unchanged pairs at a budget of 4,000 calls. *early stopping* uses an anytime-valid
  test: it blocks 0.9% and spends 42% fewer calls on harmful transitions than the same tests with one look at the end. Its
  decision error is higher (22.1% against 18.0%). `results/benchmark/early_stopping.csv`
- **The main findings point the same way on 45 further changes of the prompt.** Five predictions were fixed before the first of the
  450,040 new responses existed ([data/protocol/PROMPT_TRACK.md](data/protocol/PROMPT_TRACK.md)). All five have the right sign, and
  eight of the nine intervals behind them exclude zero. With
  4,000 calls, the decision error of *replay + check* is 23.0% against 29.1% for `stratified` (6.0 points lower, 3.4 to 9.0), and
  that of *fixed questions* is 23.9% (5.2 points lower, -0.7 to 12.2, not clear). With 250 calls, `replay` ships 41.9% of the
  harmful transitions, and `representative`, `balanced` and `per-language` ship 78% to 88%. With 4,000 calls it blocks 20.1% of
  the harmless ones, and those three at most 2.3%. One finding does not repeat: with 4,000 calls, `replay` is not clearly worse
  than `stratified` (0.8 points, -5.3 to 8.0). The best reference gate is `replay x3` (27.4%), and the lead of *replay + check*
  over it is not clear (4.4 points, -2.0 to 12.8). The intervals rest on nine new configurations of the same models and
  questions, and 32 of the 45 labels are uncertain: the lead of *replay + check* over `stratified` survives any two wrong
  labels, but some choices of three turn it around.
  `results/prompt_changes/`, [guide](docs/BENCHMARK.md#the-prompt-track)

<p align="center">
  <img src="reproduction/generated/fig_cost.png" width="100%"
       alt="Three line charts over call budgets from 50 to 8,000. Harmful transitions that ship fall for all gates and are lowest for the replay gates. Harmless transitions that are blocked rise to about 20% for the replay gates and stay near 1% for most others. The decision error, their mean, is lowest for the replay gates up to 250 calls and for the gates with a test per language from 4,000 calls.">
</p>

<p align="center"><sub>
  The two kinds of error, and their mean, against the call budget. Replay gates miss the least harm with few calls. They
  also block the most harmless transitions, and more calls do not change this. The vertical scales differ.
</sub></p>

<p align="center">
  <img src="reproduction/generated/fig_tradeoff.png" width="100%"
       alt="Two trade-off curves and a scatter plot. With 250 calls all gates lie close to one curve. With 4,000 calls the per-language and balanced gates are closest to the lower left corner and the replay gates are farthest from it. In the scatter plot, 20 of the 31 transitions that improve the average by more than one point look worse on the replay suite.">
</p>

<p align="center"><sub>
  Why replay stops improving. <b>(a, b)</b> Both kinds of error at every error level; markers show the level of 5%, and
  curves closer to the lower left corner are better. <b>(c)</b> Each dot is a transition: 20 of the 31 that are better for
  users by more than one point still look worse on the replay suite.
</sub></p>

## How the benchmark works

One replay of a decision has four steps:

1. **Production window.** 4,000 queries are drawn by traffic weight and answered with the suite runs of an earlier
   version. Its wrong answers are the production failures.
2. **Replay suite.** The failures that the deployed version passes in one verification run become the replay suite.
3. **Gate.** The gate requests runs. Each request returns a stored gate run and is charged to the budget.
4. **Score.** The gate blocks or ships, and the reference estimate scores the decision.

The sampled runs of every item are split by their index, and no run serves two purposes:

| Pool (name in the files) | Used for | Runs per item |
|---|---|---|
| suite runs (`select`) | production failures, and the check that a failure is fixed | 2 |
| gate runs (`gate`) | everything a gate can request | 3 on our dataset, 2 on the public ones |
| reference runs (`truth`) | the reference estimate of every failure rate; hidden from every gate | 7 on our dataset, 6 on the public ones |

- **Harm.** A transition is harmful under the benchmark's thresholds if the reference runs show a rise of the failure
  rate by more than 1 point overall or by more than 2 points in one language. The thresholds are a setting, and the
  benchmark reports the results under other values too.
- **Tracks.** `releases` (transitions and unchanged pairs at eight budgets), `traffic` (95%, 60% and 20% English instead
  of 80%), `levels` (ten error levels from 0.1% to 90%) and `sequences` (20 unchanged pairs in a row, and two
  development histories with five prompt changes each).
- **Intervals.** The 105 transitions share 19 configurations, so they are not independent. Intervals come from a
  bootstrap over candidate configurations, and differences between gates are paired.
- **Determinism.** Every random stream is derived from the seed, the dataset, the transition, the replay, the gate's
  name and the budget. A result does not depend on which other gates run or on the number of processes, and a rerun
  gives identical files.

| Part | Code |
|---|---|
| interface between a gate and the benchmark | [replaygate/benchmark/api.py](replaygate/benchmark/api.py) |
| the 13 reference gates | [replaygate/benchmark/gates.py](replaygate/benchmark/gates.py) |
| transitions, suites and draws of outcomes: the part a gate never sees | [replaygate/benchmark/world.py](replaygate/benchmark/world.py) |
| tracks and parallel runs | [replaygate/benchmark/runner.py](replaygate/benchmark/runner.py) |
| scores, intervals and paired differences | [replaygate/benchmark/metrics.py](replaygate/benchmark/metrics.py) |
| statistical tests for gates | [replaygate/benchmark/tools.py](replaygate/benchmark/tools.py) |
| command line and leaderboard | [replaygate/benchmark/main.py](replaygate/benchmark/main.py) |
| settings: datasets, thresholds, budgets, traffic, gates | [configs/benchmark/default.json](configs/benchmark/default.json) |

<details>
<summary><b>The 13 reference gates</b></summary>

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
| `per-language` | one item-clustered test per language, at the error level divided by the number of languages; every language gets a minimum share of the sample | both |
| `language+recurrence` | the per-language tests plus a replay test, under one error budget | both |
| `stratified` | the same plus a test of the overall change | both |

</details>

## Data and models

| Dataset | Task and answer | Languages | Items | Licence |
|---|---|---|---|---|
| Ours (generated) | arithmetic and record lookup; integer or record ID | en, es, zh, hi, sw | 2,000 (1,667 used) | CC BY 4.0 |
| Belebele | reading comprehension; option A to D | en, es, zh, hi, sw | 750 | CC BY-SA 4.0 |
| Global-MMLU | knowledge questions; option A to D | en, es, zh, hi, sw | 750 | Apache 2.0 |
| MGSM-Rev2 | maths word problems; integer | en, es, zh, sw | 600 | CC BY-SA 4.0 |
| XQuAD | question answering; text span | en, es, zh, hi | 400 | CC BY-SA 4.0 |

The bank holds 4,500 items, and 4,167 are used after a review of our translated templates. The public questions are
fixed random samples that are parallel across languages. Every configuration answered the items of its datasets 10 or
12 times at temperature 0.7 and once at temperature 0.

| Family | Configurations |
|---|---|
| Qwen3 (8) | Qwen3-8B with 16-bit, 8-bit and 4-bit weights, with a weaker retriever and with a prompt fix; Qwen3-4B (16-bit); Qwen3-30B-A3B (8-bit and 4-bit) |
| Gemma 3 (6) | Gemma-3-12B-it with 16-bit, 8-bit and 4-bit weights, as the 4-bit checkpoint from quantization-aware training, and with a weaker retriever; Gemma-3-4B-it (16-bit) |
| Llama 3 (5) | Llama-3.1-8B-Instruct with 16-bit, 8-bit and 4-bit weights and with a weaker retriever; Llama-3.2-3B-Instruct (16-bit) |

The 19 configurations come from 8 open checkpoints and were served with llama.cpp under the same settings.
`configs/main/` records the repository revision, weight checksum, server build and flags of each one.

**Use the data without the package.** The outcomes are also released as open tables:

```python
import pandas as pd

outcomes = pd.read_parquet("data/tables/outcomes.parquet")   # one row per graded response
pairs = pd.read_csv("data/tables/release_pairs.csv")         # one row per transition
```

Reading the parquet file needs pyarrow (`pip install -e ".[tables]"`). The [data card](data/DATA_CARD.md) describes
every file and column.

**What the grades rest on.** A deterministic program grades every response, and it stays the only grader. It reads the last
answer that a response states. In a blinded audit of 1,000 responses that played no part in its development, two
language-model judges from one provider agree on the final answer in 99.0% of the bank, and their shared reading changes
the grade of 1.5% (95% interval 0.5 to 4.5): 1.1% are false fails and 0.3% false passes. A judge from a second provider,
added later, would change 1.9% (0.7 to 5.1). No person checked the grades or the translations. Version 1.0.0 used an older grader that took some first guesses for final answers. The
[data card](data/DATA_CARD.md#grading) describes the correction and its effect, and explains how to add another judge.

**Raw responses.** Everything that the benchmark needs is in this repository (about 50 MB). The response texts behind the
outcome banks are a separate download of the release `v2.0.0`:
[ReplayGate-raw-responses.zip](https://github.com/dineth99-bit/ReplayGate/releases/download/v2.0.0/ReplayGate-raw-responses.zip)
(240 MB, 1.5 GB unpacked) holds 2.4 million responses with grades, seeds and request settings. The 450,040 responses of the
prompt track are in
[ReplayGate-raw-responses-prompts.zip](https://github.com/dineth99-bit/ReplayGate/releases/download/v2.2.0/ReplayGate-raw-responses-prompts.zip)
(44 MB, 243 MB unpacked) of the release `v2.2.0`. Both are needed only to rebuild the banks or to audit the grader. Unzip them
at the repository root, which creates `data/raw/`. These commands rebuild the banks:

```bash
python scripts/export_banks.py --out rebuilt_banks      # compare the outcomes with those in data/banks/
python experiments/prompt_changes/export.py             # the banks of the prompt track
```

<details>
<summary><b>Collecting new model responses (GPU)</b></summary>

1. **Weights.** `scripts/prepare_weights.sh <hf_repo> <revision> <stem> yes` downloads a checkpoint at a pinned
   revision, converts it to BF16 GGUF and quantizes it to Q8_0 and Q4_K_M with llama.cpp release b11541 (no
   importance matrix). Repositories and revisions are in the `artifact` field of each configuration; the expected
   hashes are in `manifests/sha256_weights.txt`.
2. **Servers.** Build llama.cpp b11541 with CUDA and start one server per weight file:
   `LLAMA_SERVER=/path/to/llama-server MODELS_DIR=/path/to/models scripts/serve.sh qwen3-8b-bf16`. Every
   configuration uses the same flags (`-ngl all --jinja --reasoning-format none -np 24 -c 98304 --seed 0 -fa on`).
3. **Responses.**

   ```bash
   python -m replaygate ping --items data/items/ours.jsonl --configs configs/main/ours.json
   python -m replaygate build-bank --items data/items/ours.jsonl --configs configs/main/ours.json \
          --runs 8 --t0-runs 1 --workers 24 --db bank_ours.sqlite
   python -m replaygate export-bank --db bank_ours.sqlite --items data/items/ours_llmreview_primary.jsonl \
          --configs configs/main/ours.json --out bank_ours.npz
   ```

   Every request sends its sampling settings explicitly (temperature 0.7 or 0, `top_p` 1.0, `top_k` 0, `min_p` 0,
   `repeat_penalty` 1.0, at most 384 new tokens), and its seed is derived from (configuration, item, temperature,
   run), so a rerun sends the same requests. `scripts/build_runs.py` adds runs with chosen indices to an existing
   database, as used for the fresh gate runs, the second fix, the sequential-fix experiment and label validation.

**Item files.** The released item files are the frozen versions used in the paper. They can be rebuilt with:

```bash
python -m replaygate make-items --cases 200 --seed 2026 --out data/items/ours.jsonl
python -m replaygate add-external --dataset belebele --languages en,es,zh,hi,sw \
       --source data/external/belebele --n 150 --seed 2026 --out data/items/belebele.jsonl
python -m replaygate add-external --dataset global_mmlu --languages en,es,zh,hi,sw --source hf --subset CA \
       --drop-misaligned --n 150 --seed 2026 --out data/items/gmmlu.jsonl
python -m replaygate add-external --dataset mgsm --languages en,es,zh,sw \
       --n 150 --seed 2026 --out data/items/mgsm.jsonl
python -m replaygate add-external --dataset xquad --languages en,es,zh,hi \
       --n 100 --seed 2026 --out data/items/xquad.jsonl
```

For Belebele, unzip the official release into `data/external/belebele` first. `scripts/reproduce_all.sh` rebuilds
`ours_llmreview_primary.jsonl` (the template exclusions) and the Q3 cases and checks them against the released files.
The [guide](docs/BENCHMARK.md#use-your-own-models) explains how to run the benchmark on a bank of your own models.

</details>

## Reproduce the paper

```bash
pip install -r requirements.txt && pip install -e .
bash reproduction/run_all.sh     # every result, table and figure of the paper
git status --short               # no output: the regenerated files are byte-identical
```

The script takes about six minutes with 40 processes and needs no GPU and no download. `requirements.txt` pins the
versions behind the released results (Python 3.12). `JOBS=8 bash reproduction/run_all.sh` sets the number of processes;
the results do not depend on it. [reproduction/README.md](reproduction/README.md) maps every table and figure of the
paper to its script and file, and `reproduction/generated/numbers.csv` lists every number of the text with its source.

## Repository layout

```
replaygate/            Python package
  benchmark/             the benchmark: gate interface, reference gates, tracks, scores, command line
  tasks/                 item generator (arithmetic, record lookup), prompts, loaders for public datasets
  answers.py             answer extraction and grading (primary and strict grader)
  bank/                  outcome-bank builder (resumable sqlite) and .npz export / loader
  models/                OpenAI-compatible client and configuration files
  analysis/              run pools, suites, item-clustered tests and the analyses of the study
  sequential_dev.py      failure categoriser and version bookkeeping of the development histories
  stats.py               exact McNemar / binomial tests, Wilson intervals, e-processes
docs/                  guide to the benchmark; the study behind it
examples/              a gate to start from, and the three gates of the case study
configs/               benchmark settings; model configurations with weight hashes and request settings
data/                  outcome banks, open tables, items, labels, reviews, the grading audit, protocols, DATA_CARD.md
experiments/           one folder per analysis; benchmark/ holds the analyses of the benchmark paper, prompt_changes/ the prompt track
results/               every result table; benchmark/ holds the reference results, gates/ the submitted gates
reproduction/          tables, figures and numbers of the benchmark paper; the script behind LEADERBOARD.md
paper/                 figures and number register of the study
human_audit/           prepared kits for a human audit of the translations and of the grader (not carried out yet)
scripts/               full reproduction of the study, open tables, server launcher, weight preparation
manifests/             SHA-256 of weight files, item files and downloaded source files
tests/                 unit and end-to-end tests
```

## Scope and limits

ReplayGate is made for comparing rules and statistical tests for release decisions, and for planning evaluation
budgets. It is not made for ranking models. Keep in mind:

- **No deployment was studied.** Production traffic, failures and suites are simulated from the bank, and real teams
  choose tests in other ways.
- **The transitions share models.** The 105 transitions are built from 19 configurations of 8 checkpoints in three model
  families, with 3 to 30 billion parameters, on one inference engine.
- **Harm is an estimate.** 57 of the 105 transitions have a label that is certain at the 95% level, and only 31
  transitions are harmless, 12 of them from one deployed model. The leaderboard gives the decision error on the certain labels as well. If 24 later runs per
  item are added to the reference runs, 4 labels change and the order of the gates stays the same
  (`results/benchmark/label_checks.csv`).
- **The intervals hold for this benchmark.** They do not cover other deployed models, model families or datasets.
  `results/benchmark/leave_out.csv` shows the main comparisons without each of them.
- **The bank is finite.** Above 1,000 calls, many calls on the public datasets return a response that the gate has already
  seen. The gates are also tested on the questions that define the labels.
- **The grader is a program.** Two language-model judges from one provider would change about 1.5% of its grades, and a
  judge from another provider 1.9%. No person has checked the grades or the translations of our items.
- **Short answers, five languages.** All tasks have answers that code can check, and Swahili is the only language here
  that is usually called low-resource.

The [data card](data/DATA_CARD.md) has the complete list.

## Versions and tests

```bash
pip install -e ".[test]"
pytest -q                 # 413 tests, about a minute
```

The tests include an end-to-end run against a fake model server. Python 3.10 or later is required. With the pinned
versions of `requirements.txt`, a rerun gives byte-identical result files.

This is version 2.2.1 of the benchmark, the version of the paper. Results are comparable within a major version: a
change to the bank, the grader, the pools, the thresholds or the scores raises it. Versions 2.1.0,
2.1.1, 2.2.0 and 2.2.1 have the same main bank and the same reference scores as 2.0.0. They add submitted gates, analyses, a third
judge in the audit of the grader, and the prompt track with banks of its own. Version 2.0.0 corrected the grader, so the scores
of 1.0.0 are not comparable. [CHANGELOG.md](CHANGELOG.md) lists the changes.

## Citation

If you use ReplayGate, please cite this repository and its version. [CITATION.cff](CITATION.cff) has the same entry in a
machine-readable form.

```bibtex
@misc{jayakody2026replaygate,
  title        = {{ReplayGate}: A Benchmark for Reliable Multilingual {LLM} Release Decisions},
  author       = {Jayakody, Dineth},
  year         = {2026},
  note         = {Version 2.2.1},
  howpublished = {\url{https://github.com/dineth99-bit/ReplayGate}}
}
```

## Licences

| Part | Licence |
|---|---|
| Code | Apache License 2.0 ([LICENSE](LICENSE)) |
| Our items, templates and the outcomes on them | CC BY 4.0 |
| Items and outcomes from Belebele, MGSM-Rev2 and XQuAD | CC BY-SA 4.0 (share-alike, as in the sources) |
| Items and outcomes from Global-MMLU | Apache 2.0 |

**Model outputs.** Responses of Llama 3.1 and Llama 3.2 models are subject to the Llama 3.1 and Llama 3.2 Community
Licenses ("Llama 3.1 is licensed under the Llama 3.1 Community License, Copyright © Meta Platforms, Inc. All Rights
Reserved.", and the same for Llama 3.2). Built with Llama. Gemma outputs are subject to the Gemma Terms of Use.

## Contributing and contact

Questions, reports of errors in the data or the code, and new gates for the leaderboard are welcome through the
[issue tracker](https://github.com/dineth99-bit/ReplayGate/issues) and pull requests of this repository.

## Acknowledgements

ReplayGate builds on the public benchmarks Belebele, Global-MMLU, MGSM-Rev2 and XQuAD, on the open models Qwen3,
Gemma 3, Llama 3.1 and Llama 3.2, and on llama.cpp. We thank their authors. The [data card](data/DATA_CARD.md) lists the
sources and versions.
