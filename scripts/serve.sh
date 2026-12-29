#!/usr/bin/env bash
# Start one llama-server for one configuration, with the flags used for every configuration in the paper.
# Only the weight file, port and alias differ between configurations. The ports match base_url in the
# configuration files (configs/main/*.json, configs/ours_extended.json, configs/sequential.json).
#
# Usage:   scripts/serve.sh <alias> [start|stop]
# Env:     LLAMA_SERVER  path to llama-server built from llama.cpp release b11541 (default: llama-server on PATH)
#          MODELS_DIR    directory holding the GGUF files listed in manifests/sha256_weights.txt (default ./models)
#          GPU           CUDA device index (default 0)
#          LOG_DIR       server logs and pid files (default ./logs)
set -euo pipefail
BIN=${LLAMA_SERVER:-llama-server}
M=${MODELS_DIR:-$PWD/models}
LOG_DIR=${LOG_DIR:-$PWD/logs}
GPU=${GPU:-0}
declare -A FILE=(
  [qwen3-8b-bf16]=qwen3-8b-bf16.gguf        [qwen3-8b-q8]=qwen3-8b-q8_0.gguf      [qwen3-8b-q4]=qwen3-8b-q4_k_m.gguf
  [qwen3-4b-bf16]=qwen3-4b-bf16.gguf
  [gemma3-12b-bf16]=gemma3-12b-bf16.gguf    [gemma3-12b-q8]=gemma3-12b-q8_0.gguf  [gemma3-12b-q4]=gemma3-12b-q4_k_m.gguf
  [gemma3-12b-qat]=gemma-3-12b-it-q4_0.gguf [gemma3-4b-bf16]=gemma3-4b-bf16.gguf
  [llama31-8b-bf16]=llama31-8b-bf16.gguf    [llama31-8b-q8]=llama31-8b-q8_0.gguf  [llama31-8b-q4]=llama31-8b-q4_k_m.gguf
  [llama32-3b-bf16]=llama32-3b-bf16.gguf    [llama31-8b-q8d]=llama31-8b-q8d.gguf
  [qwen3-30b-a3b-q8]=qwen3-30b-a3b-q8_0.gguf [qwen3-30b-a3b-q4]=qwen3-30b-a3b-q4_k_m.gguf )
declare -A PORT=( [qwen3-8b-bf16]=8001 [qwen3-8b-q8]=8002 [qwen3-8b-q4]=8003 [qwen3-4b-bf16]=8004
  [gemma3-12b-bf16]=8011 [gemma3-12b-q8]=8012 [gemma3-12b-q4]=8013 [gemma3-12b-qat]=8014 [gemma3-4b-bf16]=8015
  [llama31-8b-bf16]=8021 [llama31-8b-q8]=8035 [llama31-8b-q4]=8023 [llama32-3b-bf16]=8024 [llama31-8b-q8d]=8036
  [qwen3-30b-a3b-q8]=8041 [qwen3-30b-a3b-q4]=8042 )
FLAGS=(-ngl all --jinja --reasoning-format none -np 24 -c 98304 --seed 0 -fa on --host 127.0.0.1)

A=${1:?usage: scripts/serve.sh <alias> [start|stop]}; CMD=${2:-start}
[ -n "${FILE[$A]:-}" ] || { echo "unknown alias $A; known: ${!FILE[*]}"; exit 2; }
mkdir -p "$LOG_DIR"; PIDF=$LOG_DIR/server_$A.pid; P=${PORT[$A]}
if [ "$CMD" = stop ]; then
  [ -f "$PIDF" ] && kill "$(cat "$PIDF")" 2>/dev/null || true; rm -f "$PIDF"; exit 0
fi
CUDA_VISIBLE_DEVICES=$GPU nohup "$BIN" -m "$M/${FILE[$A]}" --port "$P" --alias "$A" "${FLAGS[@]}" \
  > "$LOG_DIR/server_$A.log" 2>&1 &
echo $! > "$PIDF"
for _ in $(seq 1 300); do
  if curl -sf "http://127.0.0.1:$P/health" >/dev/null; then echo "$A ready on port $P"; exit 0; fi
  kill -0 "$(cat "$PIDF")" 2>/dev/null || { echo "$A exited; see $LOG_DIR/server_$A.log"; tail -n 20 "$LOG_DIR/server_$A.log"; exit 1; }
  sleep 1
done
echo "$A not ready after 300 s"; exit 1
