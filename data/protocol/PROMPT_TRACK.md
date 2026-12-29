# Protocol of the prompt track

Fixed on 29 December 2026, before any response of this track existed. `PROMPT_TRACK.sha256` holds the checksums of this file and
of the files that define the track. Later changes are listed under "Deviations" at the end.

## Why

A review of a draft of the paper pointed out that only one of the 105 transitions of the benchmark is a change of the prompt,
although teams change prompts often. It also pointed out that few transitions are harmless. The two gates of the case study
were designed with results on the 105 transitions, so they need a test on transitions that played no part in their design.

## Transitions

Three deployed models: Qwen3-8B with 16-bit weights, Gemma-3-12B in the 4-bit version of its developer, and Llama-3.1-8B with
8-bit weights. For each of them three changes of the prompt (`configs/prompt_track.json`):

- `english`: the instruction and the labels ("Question:", "Options:", ...) are in English for every item. The question, the options
  and the context stay in the language of the user. Nothing changes for English items.
- `last`: the same text, with the instruction after the question instead of before it.
- `short`: the instruction holds only the sentences about the answer format, without "Answer the question."

No new text was written or translated for these prompts. Three models, three changes and five datasets give 45 transitions. The
items, the grader, the sampling settings, the server and its flags are those of the main bank.

## Runs

Temperature 0.7; twelve runs per item on our dataset and ten on the public ones, with the seeds of `replaygate/bank/builder.py`.
The pools are those of the main bank: runs 0 and 1 build the suites, runs 2 to 4 (public: 2 and 3) answer the gate, and all later
runs form the reference estimate. The prompts `qwen3-8b-bf16` and `gemma3-12b-qat` have their responses in the main bank. The 8-bit file
of Llama was converted in another way than that of the bank, so its present prompt is run again here. Suites use the bugs of the
same smaller models as in the main bank.

A check of the server: one run of the present prompts of Qwen and Gemma is repeated with the old seeds on a random part of the
items. It is reported whether the failure rates differ.

## Gates and scores

The 13 reference gates, `replay + check` and `fixed questions`, with their released settings and code (checksums below), at 250, 1,000
and 4,000 calls, 200 replays per transition, the traffic mix and the thresholds for harm of the main track. A gate that is added to
the benchmark before the outcomes of this track are analysed is run too, and it is marked as such. No gate is changed after the
outcomes are known. Labels get intervals from a bootstrap over items and runs, as in the main bank.

## Predictions

1. With 4,000 calls, `replay + check` has a lower decision error than `stratified`.
2. With 4,000 calls, `fixed questions` has a lower decision error than `stratified`.
3. With 250 calls, `replay` ships fewer harmful transitions than `representative`, `balanced` and `per-language`.
4. With 4,000 calls, `replay` blocks more harmless transitions than `representative`, `balanced` and `per-language`.
5. With 4,000 calls, `representative` ships more of the transitions with hidden harm than `stratified`.

A prediction holds if the difference has the predicted sign, and it is clear if the paired 95% interval (bootstrap over the nine
new configurations) excludes zero. A prediction about harmful, harmless or hidden-harm transitions is not tested if there are
fewer than five of them. All results are reported, whether the predictions hold or not. The transitions of this track do not
enter the main scores of the benchmark.

## Deviations

None at the time of freezing. Notes added after the responses were complete (29 December 2026):

- All 450,040 responses exist, and none is missing or empty. Transitions, gates, settings, scores and predictions are as fixed above.
- The checksums are dated 06:39 UTC, and the first response 06:41 UTC. The commit with these files followed at 06:50 UTC, before any
  outcome was analysed. No third party has confirmed the times.
- The gate `early stopping` was added before the outcomes were analysed, as "Gates and scores" allows. It is not part of the
  predictions.
- 16,668 responses of `gemma3-12b-qat-short` came from a second server on another card of the same type, with the same build, flags,
  weights and seeds, to finish earlier.
- The comparisons in `results/prompt_changes/after.csv` and the lengths in `answer_length.csv` were chosen after the outcomes were
  known. They do not change a verdict.
