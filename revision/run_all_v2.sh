#!/usr/bin/env bash
# Revision Phase 4: every analysis on the expanded (V2) banks, CPU only.
#   1. original analyses (copy of phase8/final_run.sh): analyze-suite + analyze-extras, lenient/strict;
#      ours all-items sensitivity; leave-one-language-out; pooled estimates (replaygate pool)
#   2. Phase A analyses (R1-R6, A1, A2) with the parameterized revision scripts
#   3. summaries; B2 fix release; 30B scale check
# Banks: revision/banks_v2 (revision/build/finalize_v2.py). Logs: revision/logs_v2/.
set -u
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES=""
PY=${PY:-python}
B=revision/banks_v2
L=revision/logs_v2
mkdir -p $L
COMMON="--exclude-invalid --pool-fractions 0.25,0.375,0.375"
DS="ours belebele mgsm global_mmlu xquad"
export RG_BANKS=$B RG_A=revision/A_v2 RG_RESULTS=results_v2

primary() {   # $1 = lenient|strict
  local sfx out; [ "$1" = strict ] && sfx=_strict || sfx=""; out=results_v2$sfx
  local arg=""; for d in $DS; do arg="$arg,$d=$B/bank_${d}${sfx}.npz"; done
  $PY -m replaygate analyze-suite --out $out $COMMON --banks "${arg#,}" > $L/analyze_suite_$1.log 2>&1
  echo "analyze-suite $1 exit $?" >> $L/status.log
  for d in $DS; do
    $PY -m replaygate analyze-extras --bank $B/bank_${d}${sfx}.npz --out $out/$d $COMMON --n-boot 1000 > $L/extras_$1_$d.log 2>&1
    echo "extras $1 $d exit $?" >> $L/status.log
  done
  $PY -m replaygate pool --results $out > $L/pool_$1.log 2>&1
  echo "pool $1 exit $?" >> $L/status.log
}
sens() {
  local sfx; [ "$1" = strict ] && sfx=_strict || sfx=""
  local out=results_v2${sfx}_sens_all/ours
  $PY -m replaygate analyze --bank $B/bank_ours_all${sfx}.npz --out $out $COMMON > $L/sens_all_$1.log 2>&1
  echo "sens_all analyze $1 exit $?" >> $L/status.log
  $PY -m replaygate analyze-extras --bank $B/bank_ours_all${sfx}.npz --out $out $COMMON --n-boot 1000 > $L/sens_all_extras_$1.log 2>&1
  echo "sens_all extras $1 exit $?" >> $L/status.log
}
lolo() {
  local keep; keep=$(echo en es zh hi sw | tr ' ' '\n' | grep -vx "$1" | paste -sd,)
  $PY -m replaygate analyze --bank $B/bank_ours.npz --out results_v2_lolo/no_$1 --languages $keep $COMMON > $L/lolo_$1.log 2>&1
  echo "lolo no_$1 exit $?" >> $L/status.log
}
phaseA() {
  mkdir -p $RG_A
  $PY revision/run_phaseA.py $1 > $L/run_A_$1.log 2>&1; echo "phaseA $1 exit $?" >> $L/status.log
  $PY revision/run_phaseA2.py $1 > $L/run_A2_$1.log 2>&1; echo "phaseA2 $1 exit $?" >> $L/status.log
}
echo "start $(date -Is)" > $L/status.log
primary lenient & primary strict & sens lenient & sens strict &
for l in es zh hi sw; do lolo $l & done
for d in $DS; do phaseA $d & done
wait
$PY revision/summarize_A.py > $L/summarize_A.log 2>&1; echo "summarize_A exit $?" >> $L/status.log
$PY revision/summarize_R5.py > $L/summarize_R5.log 2>&1; echo "summarize_R5 exit $?" >> $L/status.log
$PY revision/summarize_A2.py > $L/summarize_A2.log 2>&1; echo "summarize_A2 exit $?" >> $L/status.log
$PY revision/summarize_A_extra.py > $L/summarize_A_extra.log 2>&1; echo "summarize_A_extra exit $?" >> $L/status.log
$PY revision/summarize_budget_prop.py > $L/summarize_budget.log 2>&1; echo "summarize_budget exit $?" >> $L/status.log
$PY revision/summarize_by_family.py > $L/summarize_by_family.log 2>&1; echo "summarize_by_family exit $?" >> $L/status.log
$PY revision/run_B2_30B_v2.py > $L/b2_30b.log 2>&1; echo "B2/30B exit $?" >> $L/status.log
echo "FINISHED $(date -Is)" >> $L/status.log
