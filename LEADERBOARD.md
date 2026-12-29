# ReplayGate leaderboard

Error level 5% per decision; rates in % with 95% intervals; lower is better. The decision error is the mean of two rates (the balanced error rate): harmful transitions that ship, which are missed regressions, and harmless transitions that are blocked, which are false blocks. A transition is a change from one stored model configuration to another; no configuration was deployed to users. Harmful: worse by more than 1 point overall or 2 points in a language, as estimated from the reference runs. A gate is valid, and ranked, unless it is shown to block unchanged models more often than 5% of the time: the whole interval of "Unchanged blocked" lies above 5%. Valid therefore means "not shown to exceed 5%", which is weaker than "shown to stay within 5%". A star marks the valid gates for which the stricter statement is open, because their interval reaches above 5%. Mix-ups: how often a gate finds more evidence against a harmless transition than against a harmful one, whatever the error level (50% = coin flip). On certain labels: the decision error over the transitions whose label is certain at the 95% level. The decision error on all transitions also counts the errors of uncertain labels, and the certain ones are the easier cases, so read the two numbers together.

This table: 74 harmful and 31 harmless transitions, of which 49 and 8 have a certain label.

## At most 250 model calls per decision

| Rank | Gate | Decision error | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups | Missed non-English regressions | Hidden harm shipped | Calls |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | replay x3 | 25.2 [15.0, 37.5] | 10.3 | 32.8 | 17.7 | 3.0 [2.7, 3.4] | 17.8 | 22.0 | 57.7 | 209 |
| 2 | replay | 25.3 [15.6, 37.1] | 11.0 | 34.9 | 15.8 | 2.5 [2.2, 2.9] | 17.3 | 24.5 | 59.0 | 181 |
| 3 | replay + check (submitted) | 27.3 [19.1, 37.0] | 16.6 | 47.9 | 6.7 | 0.9 [0.7, 1.1] | 15.8 | 36.1 | 68.7 | 250 |
| 4 | language+recurrence | 31.3 [22.4, 41.5] | 20.0 | 54.4 | 8.1 | 0.6 [0.4, 0.8] | 18.7 | 43.3 | 72.1 | 242 |
| 5 | stratified | 31.4 [22.9, 41.0] | 20.7 | 56.0 | 6.7 | 0.7 [0.6, 0.9] | 19.5 | 44.5 | 75.1 | 237 |
| 6 | balanced | 33.3 [27.3, 39.8] | 26.1 | 65.6 | 1.0 | 2.2 [1.9, 2.5] | 16.1 | 52.4 | 89.6 | 250 |
| 7 | representative | 34.1 [28.1, 39.8] | 27.1 | 66.5 | 1.7 | 4.6 [4.2, 5.1] * | 19.4 | 54.1 | 98.2 | 250 |
| 8 | per-language | 39.8 [35.2, 44.5] | 35.0 | 79.2 | 0.5 | 0.9 [0.7, 1.1] | 18.6 | 71.7 | 92.5 | 250 |
| 9 | early stopping (submitted) | 41.6 [37.3, 46.2] | 37.4 | 83.2 | 0.0 | 0.1 [0.0, 0.2] | 20.6 | 75.6 | 94.4 | 243 |
| 10 | fixed questions (submitted) | 43.5 [40.7, 46.8] | 40.4 | 86.9 | 0.1 | 0.2 [0.1, 0.3] | 21.1 | 83.9 | 91.0 | 240 |
| 11 | always-ship | 50.0 [50.0, 50.0] | 50.0 | 100.0 | 0.0 | 0.0 [0.0, 0.0] | 50.0 | 100.0 | 100.0 | 0 |
| not valid | sample-drop | 25.7 [18.6, 32.6] | 19.1 | 36.5 | 14.8 | 31.0 [30.0, 32.0] | 25.2 | 26.9 | 80.8 | 250 |
| not valid | language-drop | 33.2 [26.3, 38.8] | 27.7 | 5.4 | 61.0 | 74.9 [74.0, 75.8] | 33.1 | 3.4 | 11.3 | 250 |
| not valid | recorded-test | 47.6 [45.4, 50.0] | 48.8 | 0.0 | 95.1 | 83.9 [83.1, 84.6] | 39.0 | 0.0 | 0.1 | 103 |
| not valid | recorded-drop | 50.0 [50.0, 50.0] | 50.0 | 0.0 | 100.0 | 99.1 [98.9, 99.3] | 50.0 | 0.0 | 0.0 | 103 |
| not valid | all-pass | 50.0 [50.0, 50.0] | 50.0 | 0.0 | 100.0 | 99.5 [99.3, 99.6] | 50.0 | 0.0 | 0.0 | 103 |

replay + check (submitted) minus replay x3, the best valid reference gate: +2.1 points [-3.3, 6.4], no clear difference.
early stopping (submitted) minus replay x3, the best valid reference gate: +16.4 points [5.2, 24.5].
fixed questions (submitted) minus replay x3, the best valid reference gate: +18.3 points [7.5, 27.1].

## At most 1,000 model calls per decision

| Rank | Gate | Decision error | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups | Missed non-English regressions | Hidden harm shipped | Calls |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | replay + check (submitted) | 18.6 [11.1, 27.7] | 6.2 | 29.2 | 7.9 | 2.7 [2.3, 3.0] | 10.6 | 18.6 | 54.3 | 1,000 |
| 2 | balanced | 22.0 [15.0, 29.7] | 11.0 | 42.9 | 1.2 | 3.8 [3.4, 4.2] | 11.7 | 27.5 | 76.2 | 958 |
| 3 | stratified | 22.5 [14.0, 32.6] | 8.8 | 37.1 | 8.0 | 1.9 [1.6, 2.2] | 12.7 | 25.9 | 59.9 | 945 |
| 4 | language+recurrence | 22.8 [14.0, 33.3] | 8.5 | 36.0 | 9.6 | 1.9 [1.6, 2.2] | 13.1 | 25.1 | 57.0 | 948 |
| 5 | replay x3 | 23.6 [13.6, 36.3] | 8.0 | 26.9 | 20.3 | 4.8 [4.4, 5.3] * | 16.9 | 17.0 | 52.5 | 573 |
| 6 | fixed questions (submitted) | 23.9 [15.7, 33.2] | 12.9 | 47.0 | 0.8 | 1.6 [1.4, 1.9] | 9.6 | 36.3 | 63.2 | 997 |
| 7 | replay | 24.7 [15.0, 36.2] | 10.5 | 33.4 | 15.9 | 2.2 [1.9, 2.5] | 17.4 | 23.2 | 58.2 | 207 |
| 8 | early stopping (submitted) | 26.5 [17.7, 36.4] | 14.9 | 52.7 | 0.2 | 0.7 [0.5, 0.9] | 12.7 | 39.7 | 73.3 | 785 |
| 9 | per-language | 27.0 [19.7, 35.2] | 16.2 | 53.0 | 1.0 | 2.6 [2.3, 3.0] | 11.5 | 40.8 | 74.2 | 1,000 |
| 10 | representative | 28.4 [21.0, 35.3] | 19.3 | 55.8 | 1.0 | 4.5 [4.1, 5.0] | 16.3 | 41.2 | 98.7 | 1,000 |
| 11 | always-ship | 50.0 [50.0, 50.0] | 50.0 | 100.0 | 0.0 | 0.0 [0.0, 0.0] | 50.0 | 100.0 | 100.0 | 0 |
| not valid | sample-drop | 22.1 [14.5, 29.7] | 14.8 | 34.6 | 9.6 | 26.8 [25.9, 27.8] | 22.4 | 24.7 | 87.0 | 1,000 |
| not valid | language-drop | 27.9 [19.4, 35.6] | 22.8 | 3.6 | 52.1 | 71.1 [70.2, 72.1] | 27.4 | 2.1 | 8.7 | 1,000 |
| not valid | recorded-test | 47.6 [45.3, 50.0] | 48.7 | 0.0 | 95.1 | 84.0 [83.2, 84.7] | 38.9 | 0.0 | 0.1 | 103 |
| not valid | all-pass | 50.0 [50.0, 50.0] | 50.0 | 0.0 | 100.0 | 99.4 [99.3, 99.6] | 50.0 | 0.0 | 0.0 | 103 |
| not valid | recorded-drop | 50.0 [50.0, 50.0] | 50.0 | 0.0 | 100.0 | 99.2 [99.0, 99.4] | 50.0 | 0.0 | 0.0 | 103 |

replay + check (submitted) minus balanced, the best valid reference gate: -3.5 points [-7.8, 2.8], no clear difference.
fixed questions (submitted) minus balanced, the best valid reference gate: +1.9 points [-1.3, 6.1], no clear difference.
early stopping (submitted) minus balanced, the best valid reference gate: +4.4 points [0.9, 8.8].

## At most 4,000 model calls per decision

| Rank | Gate | Decision error | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups | Missed non-English regressions | Hidden harm shipped | Calls |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | fixed questions (submitted) | 11.6 [6.0, 19.1] | 1.6 | 21.9 | 1.4 | 3.5 [3.1, 3.9] | 4.0 | 13.2 | 33.2 | 3,537 |
| 2 | replay + check (submitted) | 13.2 [7.2, 21.0] | 1.5 | 22.1 | 4.3 | 3.4 [3.1, 3.8] | 6.7 | 12.8 | 38.5 | 4,000 |
| 3 | stratified | 17.7 [9.6, 27.5] | 2.5 | 27.3 | 8.1 | 3.0 [2.6, 3.3] | 9.4 | 17.2 | 41.8 | 3,914 |
| 4 | language+recurrence | 17.9 [9.6, 27.8] | 2.5 | 26.1 | 9.8 | 3.6 [3.3, 4.1] | 9.7 | 16.5 | 38.2 | 3,914 |
| 5 | per-language | 19.1 [11.7, 28.1] | 5.1 | 36.1 | 2.0 | 4.0 [3.6, 4.4] | 7.8 | 24.6 | 53.1 | 4,000 |
| 6 | balanced | 19.5 [12.3, 27.2] | 7.5 | 37.9 | 1.1 | 3.7 [3.4, 4.2] | 11.0 | 22.4 | 72.9 | 1,701 |
| 7 | early stopping (submitted) | 22.1 [13.6, 32.4] | 8.5 | 43.6 | 0.6 | 0.9 [0.7, 1.1] | 10.9 | 29.2 | 60.8 | 1,205 |
| 8 | replay x3 | 23.5 [13.4, 36.3] | 7.6 | 26.6 | 20.4 | 4.7 [4.3, 5.2] * | 16.7 | 16.8 | 52.0 | 620 |
| 9 | replay | 25.0 [15.4, 36.5] | 10.8 | 33.8 | 16.2 | 2.3 [2.0, 2.7] | 16.8 | 23.4 | 59.2 | 207 |
| 10 | representative | 26.0 [17.9, 33.7] | 15.8 | 51.7 | 0.3 | 4.6 [4.2, 5.1] * | 14.7 | 36.4 | 99.6 | 4,000 |
| 11 | always-ship | 50.0 [50.0, 50.0] | 50.0 | 100.0 | 0.0 | 0.0 [0.0, 0.0] | 50.0 | 100.0 | 100.0 | 0 |
| not valid | sample-drop | 20.8 [12.9, 28.8] | 12.7 | 34.7 | 6.9 | 20.8 [20.0, 21.7] | 20.9 | 24.9 | 90.6 | 4,000 |
| not valid | language-drop | 21.9 [13.2, 30.4] | 19.7 | 3.0 | 40.7 | 56.4 [55.4, 57.5] | 21.5 | 1.7 | 7.6 | 4,000 |
| not valid | recorded-test | 47.5 [45.2, 50.0] | 48.8 | 0.0 | 95.0 | 83.9 [83.1, 84.7] | 39.5 | 0.0 | 0.1 | 103 |
| not valid | recorded-drop | 50.0 [49.9, 50.0] | 50.0 | 0.0 | 100.0 | 99.2 [99.0, 99.4] | 50.0 | 0.0 | 0.0 | 103 |
| not valid | all-pass | 50.0 [50.0, 50.0] | 50.0 | 0.0 | 100.0 | 99.3 [99.1, 99.4] | 50.0 | 0.0 | 0.0 | 103 |

fixed questions (submitted) minus stratified, the best valid reference gate: -6.0 points [-12.1, -1.5].
replay + check (submitted) minus stratified, the best valid reference gate: -4.5 points [-8.4, -1.4].
early stopping (submitted) minus stratified, the best valid reference gate: +4.4 points [-1.7, 9.6], no clear difference.

## Add your gate

1. Write a gate: a class with one method that receives a call budget and decides to ship or to block
   (`docs/BENCHMARK.md`, `examples/`).
2. Run it with the default settings: `python -m replaygate benchmark --gate my_gate.py:MyGate --out results/gates/my_gate`.
   The harness counts the model calls and stops a gate that exceeds its budget.
3. Run `python reproduction/leaderboard.py` to write this file again.
4. Run `python experiments/benchmark/unseen_questions.py --gate my_gate.py:MyGate --out results/gates/my_gate`. A gate samples the
   same questions that define the true change. This run also scores it on questions that it never saw.
5. Open a pull request with the gate file and the folder `results/gates/my_gate`. A run is deterministic: we repeat it
   and list the gate if the files agree.

Gates marked "(submitted)" are not reference gates. The first three come with the benchmark and are the case study of the
paper. They were designed with results of this benchmark, so their scores are optimistic:

- replay + check (`examples/replay_check.py`): past failures raise the alarm, a multilingual sample decides.
- fixed questions (`examples/fixed_questions.py`): repeats a balanced set of questions and counts only the variation between
  runs as noise. It was written to exploit that the questions of a gate also define the labels. With 4,000 calls it has the
  lowest decision error, and also on questions that it never saw. There its error is 4.3 points higher.
- early stopping (`examples/early_stopping.py`): an anytime-valid test that may stop as soon as the new version is clearly worse.
  It saves calls and has a higher decision error than the same tests with one look at the end
  (`experiments/benchmark/early_stopping.py`).

Benchmark version 2.2.1. Written by `reproduction/leaderboard.py` from `results/benchmark/` and `results/gates/`. Every gate decides 200 times on each transition and 100 times on each unchanged pair, with the same call budget. A transition is a change from one stored model configuration to another: the responses are real, the traffic and the decisions are replayed, and no configuration was deployed to users.
