#!/usr/bin/env bash
# Main analyses (Sections 5 and 6, Appendix D.1-D.8) on the graded outcome banks in data/banks/. CPU only.
#   1. analyze-suite + analyze-extras for all five datasets, lenient and strict grading; pooled estimates
#   2. sensitivity on our benchmark: all templates (no exclusions), and leave one language out
#   3. matched-replicate analyses and the G4 component ablation per dataset, then their summaries
#   4. the first incident fix and the Qwen3-30B-A3B scale check
# Outputs: results/main/, results/main_strict/, results/all_templates*/, results/leave_one_language_out/,
# results/matched/. Logs and exit codes: logs/main/status.log. About 80 minutes on 64 cores.
set -u
cd "$(dirname "$0")/../.."
export CUDA_VISIBLE_DEVICES=""
PY=${PY:-python}
B=data/banks
L=logs/main
mkdir -p $L
COMMON="--exclude-invalid --pool-fractions 0.25,0.375,0.375"
DS="ours belebele mgsm global_mmlu xquad"
export RG_BANKS=$B RG_A=results/matched RG_RESULTS=results/main

primary() {   # $1 = lenient | strict
  local sfx out
  if [ "$1" = strict ]; then sfx=_strict; out=results/main_strict; else sfx=""; out=results/main; fi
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
all_templates() {   # $1 = lenient | strict
  local sfx out
  if [ "$1" = strict ]; then sfx=_strict; out=results/all_templates_strict/ours; else sfx=""; out=results/all_templates/ours; fi
  $PY -m replaygate analyze --bank $B/bank_ours_all${sfx}.npz --out $out $COMMON > $L/all_templates_$1.log 2>&1
  echo "all-templates analyze $1 exit $?" >> $L/status.log
  $PY -m replaygate analyze-extras --bank $B/bank_ours_all${sfx}.npz --out $out $COMMON --n-boot 1000 > $L/all_templates_extras_$1.log 2>&1
  echo "all-templates extras $1 exit $?" >> $L/status.log
}
leave_one_out() {   # $1 = the language left out
  local keep; keep=$(echo en es zh hi sw | tr ' ' '\n' | grep -vx "$1" | paste -sd,)
  $PY -m replaygate analyze --bank $B/bank_ours.npz --out results/leave_one_language_out/no_$1 --languages $keep $COMMON > $L/lolo_$1.log 2>&1
  echo "leave-one-out no_$1 exit $?" >> $L/status.log
}
matched() {   # $1 = dataset
  mkdir -p $RG_A
  $PY experiments/main/run_matched.py $1 > $L/matched_$1.log 2>&1; echo "matched $1 exit $?" >> $L/status.log
  $PY experiments/main/run_ablation.py $1 > $L/ablation_$1.log 2>&1; echo "ablation $1 exit $?" >> $L/status.log
}
echo "start $(date -Is)" > $L/status.log
primary lenient & primary strict & all_templates lenient & all_templates strict &
for l in es zh hi sw; do leave_one_out $l & done
for d in $DS; do matched $d & done
wait
for s in summarize_matched summarize_label_uncertainty summarize_ablation summarize_extra summarize_budget_prop \
         summarize_by_family run_fix_and_scale; do
  $PY experiments/main/$s.py > $L/$s.log 2>&1; echo "$s exit $?" >> $L/status.log
done
echo "finished $(date -Is)" >> $L/status.log
! grep -v "exit 0" $L/status.log | grep -q exit
