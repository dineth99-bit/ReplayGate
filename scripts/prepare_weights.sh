#!/usr/bin/env bash
# Download official safetensors at a pinned revision -> BF16 GGUF (llama.cpp b11541 converter)
# -> optional Q8_0 / Q4_K_M from that same BF16 file (llama-quantize, no imatrix)
# -> SHA-256 of everything -> delete the safetensors snapshot.
# Usage: process_model.sh <hf_repo> <revision> <out_stem> <quantize: yes|no>
set -euo pipefail
REPO=$1; REV=$2; STEM=$3; QUANT=$4
# Paths (override with environment variables):
#   MODELS_DIR  where GGUF files are written (default ./models)
#   LLAMA_CPP   llama.cpp checkout built at release b11541 (default ./engine/llama.cpp)
#   CONV_PY     Python with llama.cpp's conversion requirements (default python3)
#   HF_PY       Python with huggingface_hub installed (default python3)
OUT=${MODELS_DIR:-$PWD/models}
SRC=$OUT/src/$STEM
PROV=$OUT/provenance/$STEM
LLAMA=${LLAMA_CPP:-$PWD/engine/llama.cpp}
CONV_PY=${CONV_PY:-python3}
HF_PY=${HF_PY:-python3}
MIN_FREE_GB=${MIN_FREE_GB:-20}

mkdir -p "$SRC" "$PROV"
log() { echo "[$(date -Is)] [$STEM] $*" | tee -a "$PROV/process.log"; }
check_disk() {
  local free; free=$(df -BG --output=avail "$OUT" | tail -1 | tr -dc 0-9)
  log "free disk: ${free} GB ($1)"
  if [ "$free" -lt "$MIN_FREE_GB" ]; then log "ABORT: free disk below ${MIN_FREE_GB} GB"; exit 3; fi
}

check_disk "start"
log "download $REPO@$REV -> $SRC"
"$HF_PY" -I - "$REPO" "$REV" "$SRC" <<'EOF' 2>&1 | tail -n 2 | tee -a "$PROV/process.log"
import sys
from huggingface_hub import snapshot_download
repo, rev, d = sys.argv[1:4]
print(snapshot_download(repo_id=repo, revision=rev, local_dir=d))
EOF
check_disk "after download"
( cd "$SRC" && find . -type f -not -path './.cache/*' -print0 | sort -z | xargs -0 sha256sum ) > "$PROV/source_sha256.txt"
log "hashed $(wc -l < "$PROV/source_sha256.txt") source files"

BF16=$OUT/$STEM-bf16.gguf
log "convert -> $BF16"
"$CONV_PY" "$LLAMA/convert_hf_to_gguf.py" "$SRC" --outtype bf16 --outfile "$BF16" > "$PROV/convert.log" 2>&1
check_disk "after convert"

FILES=("$BF16")
if [ "$QUANT" = yes ]; then
  for Q in Q8_0 Q4_K_M; do
    F=$OUT/$STEM-$(echo "$Q" | tr 'A-Z' 'a-z').gguf
    log "quantize $Q -> $F (no imatrix)"
    "$LLAMA/build/bin/llama-quantize" "$BF16" "$F" "$Q" > "$PROV/quantize_$Q.log" 2>&1
    FILES+=("$F")
    check_disk "after $Q"
  done
fi
sha256sum "${FILES[@]}" | tee "$PROV/gguf_sha256.txt" | tee -a "$PROV/process.log"
ls -l "${FILES[@]}" >> "$PROV/process.log"

log "delete safetensors snapshot $SRC"
rm -rf "$SRC"
check_disk "done"
log "DONE"
