# ReplayGate leaderboard

Error level 5% per decision; rates in % with 95% intervals; lower is better. The decision error is the mean of two rates (the balanced error rate): harmful transitions that ship, which are missed regressions, and harmless transitions that are blocked, which are false blocks. A transition is a change from one stored model configuration to another; no configuration was deployed to users. Harmful: worse by more than 1 point overall or 2 points in a language, as estimated from the reference runs. A gate is valid, and ranked, unless it is shown to block unchanged models more often than 5% of the time: the whole interval of "Unchanged blocked" lies above 5%. Valid therefore means "not shown to exceed 5%", which is weaker than "shown to stay within 5%". A star marks the valid gates for which the stricter statement is open, because their interval reaches above 5%. Mix-ups: how often a gate finds more evidence against a harmless transition than against a harmful one, whatever the error level (50% = coin flip).

This table: 78 harmful and 27 harmless transitions.

## At most 250 model calls per decision

| Rank | Gate | Decision error | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups | Missed non-English regressions | Hidden harm shipped | Calls |
|---|---|---|---|---|---|---|---|---|---|
| 1 | replay | 26.9 [17.2, 38.7] | 37.3 | 16.6 | 2.4 [2.1, 2.7] | 18.1 | 24.1 | 65.1 | 182 |
| 2 | replay x3 | 27.0 [16.8, 39.2] | 35.3 | 18.7 | 3.3 [3.0, 3.7] | 18.6 | 21.6 | 63.2 | 210 |
| 3 | replay + check (submitted) | 28.7 [20.1, 38.4] | 50.2 | 7.1 | 0.8 [0.6, 1.0] | 17.0 | 36.0 | 74.8 | 250 |
| 4 | language+recurrence | 32.1 [23.1, 42.0] | 56.6 | 7.5 | 0.5 [0.4, 0.7] | 20.1 | 43.1 | 79.1 | 242 |
| 5 | stratified | 32.2 [23.7, 41.5] | 58.4 | 5.9 | 0.8 [0.6, 1.0] | 20.6 | 44.8 | 81.4 | 237 |
| 6 | balanced | 33.5 [27.4, 39.6] | 65.9 | 1.1 | 2.2 [1.9, 2.5] | 16.8 | 51.4 | 90.3 | 250 |
| 7 | representative | 35.0 [28.8, 40.6] | 68.4 | 1.5 | 4.6 [4.2, 5.1] * | 19.9 | 54.6 | 98.4 | 250 |
| 8 | per-language | 39.7 [35.1, 44.1] | 79.2 | 0.2 | 0.9 [0.7, 1.2] | 18.6 | 71.2 | 92.5 | 250 |
| 9 | always-ship | 50.0 [50.0, 50.0] | 100.0 | 0.0 | 0.0 [0.0, 0.0] | 50.0 | 100.0 | 100.0 | 0 |
| not valid | sample-drop | 26.2 [18.4, 32.8] | 38.2 | 14.2 | 31.2 [30.3, 32.2] | 25.9 | 26.9 | 81.9 | 250 |
| not valid | language-drop | 32.2 [24.9, 38.3] | 5.9 | 58.5 | 75.5 [74.6, 76.4] | 32.1 | 3.4 | 12.5 | 250 |
| not valid | recorded-test | 48.4 [46.1, 50.0] | 0.0 | 96.8 | 86.0 [85.2, 86.7] | 39.2 | 0.0 | 0.1 | 105 |
| not valid | all-pass | 50.0 [50.0, 50.0] | 0.0 | 100.0 | 99.4 [99.3, 99.6] | 50.0 | 0.0 | 0.0 | 105 |
| not valid | recorded-drop | 50.0 [50.0, 50.0] | 0.0 | 100.0 | 99.2 [99.0, 99.3] | 50.0 | 0.0 | 0.0 | 105 |

replay + check (submitted) minus replay, the best valid reference gate: +1.7 points [-3.1, 5.9], no clear difference.

## At most 1,000 model calls per decision

| Rank | Gate | Decision error | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups | Missed non-English regressions | Hidden harm shipped | Calls |
|---|---|---|---|---|---|---|---|---|---|
| 1 | replay + check (submitted) | 19.9 [12.3, 28.5] | 31.5 | 8.3 | 2.8 [2.5, 3.2] | 11.5 | 17.9 | 58.8 | 1,000 |
| 2 | balanced | 22.8 [15.6, 29.8] | 44.5 | 1.1 | 3.8 [3.4, 4.3] | 12.7 | 26.4 | 78.7 | 958 |
| 3 | language+recurrence | 23.4 [14.9, 33.1] | 38.1 | 8.8 | 1.8 [1.5, 2.1] | 14.2 | 24.4 | 61.8 | 944 |
| 4 | stratified | 23.4 [14.8, 33.0] | 39.5 | 7.4 | 2.0 [1.7, 2.3] | 14.6 | 25.3 | 66.0 | 942 |
| 5 | replay x3 | 25.5 [15.2, 38.5] | 29.3 | 21.6 | 4.8 [4.4, 5.3] * | 17.8 | 16.4 | 57.4 | 570 |
| 6 | replay | 26.2 [16.5, 38.2] | 35.8 | 16.6 | 2.4 [2.1, 2.7] | 18.3 | 22.7 | 64.0 | 209 |
| 7 | per-language | 27.3 [20.2, 35.0] | 53.8 | 0.8 | 2.6 [2.3, 3.0] | 12.5 | 39.9 | 75.0 | 1,000 |
| 8 | representative | 29.5 [21.8, 36.5] | 58.1 | 0.9 | 4.6 [4.2, 5.1] * | 17.2 | 41.4 | 98.8 | 1,000 |
| 9 | always-ship | 50.0 [50.0, 50.0] | 100.0 | 0.0 | 0.0 [0.0, 0.0] | 50.0 | 100.0 | 100.0 | 0 |
| not valid | sample-drop | 22.4 [14.6, 29.4] | 36.3 | 8.6 | 27.2 [26.3, 28.2] | 22.8 | 24.2 | 88.4 | 1,000 |
| not valid | language-drop | 26.2 [16.5, 35.0] | 4.4 | 47.9 | 71.4 [70.4, 72.4] | 25.4 | 2.4 | 11.0 | 1,000 |
| not valid | recorded-test | 48.3 [45.7, 50.0] | 0.0 | 96.5 | 86.2 [85.4, 86.9] | 39.0 | 0.0 | 0.1 | 105 |
| not valid | all-pass | 50.0 [50.0, 50.0] | 0.0 | 100.0 | 99.4 [99.2, 99.5] | 50.0 | 0.0 | 0.0 | 105 |
| not valid | recorded-drop | 50.0 [50.0, 50.0] | 0.0 | 100.0 | 99.2 [99.0, 99.4] | 50.0 | 0.0 | 0.0 | 105 |

replay + check (submitted) minus balanced, the best valid reference gate: -2.9 points [-7.3, 3.9], no clear difference.

## At most 4,000 model calls per decision

| Rank | Gate | Decision error | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups | Missed non-English regressions | Hidden harm shipped | Calls |
|---|---|---|---|---|---|---|---|---|---|
| 1 | replay + check (submitted) | 14.4 [8.3, 21.6] | 25.3 | 3.6 | 3.6 [3.2, 4.0] | 7.6 | 12.6 | 46.3 | 4,000 |
| 2 | stratified | 18.9 [11.0, 28.4] | 30.5 | 7.4 | 2.9 [2.6, 3.3] | 11.1 | 16.9 | 49.6 | 3,910 |
| 3 | language+recurrence | 19.6 [11.6, 29.2] | 29.8 | 9.4 | 3.2 [2.8, 3.6] | 11.5 | 16.8 | 46.2 | 3,912 |
| 4 | per-language | 20.2 [12.7, 28.4] | 39.1 | 1.2 | 3.9 [3.5, 4.4] | 8.9 | 24.6 | 58.1 | 4,000 |
| 5 | balanced | 20.5 [13.2, 27.5] | 39.9 | 1.0 | 3.8 [3.4, 4.3] | 11.9 | 21.4 | 75.2 | 1,701 |
| 6 | replay x3 | 25.2 [14.9, 38.4] | 28.9 | 21.5 | 4.8 [4.4, 5.3] * | 17.7 | 16.1 | 56.7 | 628 |
| 7 | replay | 26.5 [16.9, 38.2] | 36.3 | 16.6 | 2.6 [2.3, 3.0] | 17.9 | 23.0 | 65.1 | 209 |
| 8 | representative | 27.0 [18.7, 34.7] | 53.8 | 0.2 | 4.5 [4.1, 4.9] | 15.6 | 36.0 | 99.7 | 4,000 |
| 9 | always-ship | 50.0 [50.0, 50.0] | 100.0 | 0.0 | 0.0 [0.0, 0.0] | 50.0 | 100.0 | 100.0 | 0 |
| not valid | language-drop | 20.5 [10.7, 30.1] | 3.9 | 37.1 | 57.2 [56.1, 58.2] | 20.0 | 2.1 | 10.6 | 4,000 |
| not valid | sample-drop | 20.9 [12.8, 27.9] | 36.6 | 5.2 | 21.1 [20.2, 22.0] | 20.9 | 24.7 | 92.4 | 4,000 |
| not valid | recorded-test | 48.3 [45.9, 50.0] | 0.0 | 96.6 | 86.2 [85.5, 87.0] | 39.7 | 0.0 | 0.1 | 105 |
| not valid | all-pass | 50.0 [50.0, 50.0] | 0.0 | 100.0 | 99.3 [99.1, 99.5] | 50.0 | 0.0 | 0.0 | 105 |
| not valid | recorded-drop | 50.0 [50.0, 50.0] | 0.0 | 100.0 | 99.2 [98.9, 99.3] | 50.0 | 0.0 | 0.0 | 105 |

replay + check (submitted) minus stratified, the best valid reference gate: -4.5 points [-8.9, -1.5].

## Add your gate

1. Write a gate: a class with one method that receives a call budget and decides to ship or to block
   (`docs/BENCHMARK.md`, `examples/`).
2. Run it with the default settings: `python -m replaygate benchmark --gate my_gate.py:MyGate --out results/gates/my_gate`.
   The harness counts the model calls and stops a gate that exceeds its budget.
3. Run `python reproduction/leaderboard.py` to write this file again.
4. Open a pull request with the gate file and the folder `results/gates/my_gate`. A run is deterministic: we repeat it
   and list the gate if the files agree.

Gates marked "(submitted)" are not reference gates. The first one, replay + check, is the example of the paper
(`examples/replay_check.py`).

Benchmark version 1.0.0. Written by `reproduction/leaderboard.py` from `results/benchmark/` and `results/gates/`. Every gate decides 200 times on each transition and 100 times on each unchanged pair, with the same call budget. A transition is a change from one stored model configuration to another: the responses are real, the traffic and the decisions are replayed, and no configuration was deployed to users.
