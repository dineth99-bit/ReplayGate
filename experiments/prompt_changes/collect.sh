#!/usr/bin/env bash
# Collect the responses of the prompt track for one deployed model (data/protocol/PROMPT_TRACK.md). Resumable.
# The runs of the pools "select" and "gate" and the first reference runs come first, the other reference runs second.
# Usage: GPU=0 MODELS_DIR=... LLAMA_SERVER=... bash experiments/prompt_changes/collect.sh qwen3-8b-bf16|gemma3-12b-qat|llama31-8b-q8d
set -euo pipefail
cd "$(dirname "$0")/../.."
M=${1:?the name of a deployed model}; PY=${PY:-python}; export LOG_DIR=${LOG_DIR:-$PWD/logs/prompt_track}
NEW=("$M-english" "$M-last" "$M-short"); [ "$M" = llama31-8b-q8d ] && NEW=("$M" "${NEW[@]}")
mkdir -p data/raw "$LOG_DIR"; bash scripts/serve.sh "$M" start; trap 'bash scripts/serve.sh "$M" stop' EXIT
run() { $PY scripts/build_runs.py --db "data/raw/$1.sqlite" --configs configs/prompt_track.json --items "data/items/$2.jsonl" --used-only --config "$3" --runs "$4" "${@:5}"; }
if [ "$M" != llama31-8b-q8d ]; then                       # the server against the stored responses, with the same seeds
  for d in ours_llmreview_primary belebele mgsm gmmlu xquad; do run "prompts_check_$M" $d "$M" 0 --sample 200; done
fi
for part in first later; do
  for c in "${NEW[@]}"; do
    [ $part = first ] && o=0-7 p=0-5 || { o=8-11; p=6-9; }
    for d in belebele mgsm gmmlu xquad; do run "prompts_$M" $d "$c" $p; done
    run "prompts_$M" ours_llmreview_primary "$c" $o
  done
done
echo "finished $M $(date -Is)"
