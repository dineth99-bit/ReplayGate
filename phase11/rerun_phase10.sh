#!/usr/bin/env bash
# Revision 4, package 1: recompute every revision-3 analysis (phase10/) with the declared weights (decision 55),
# from the existing outcomes. CPU only. Logs: phase11/logs/rerun_*.log; status: phase11/logs/rerun_status.log.
set -u
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES=""
PY=${PY:-python}; L=phase11/logs; S=$L/rerun_status.log
echo "start $(date -Is)" > $S
for d in ours belebele mgsm global_mmlu xquad; do
  ( $PY phase10/run_offline.py $d > $L/rerun_offline_$d.log 2>&1; echo "offline $d exit $?" >> $S ) &
done
( $PY phase10/run_fresh.py > $L/rerun_fresh.log 2>&1; echo "run_fresh exit $?" >> $S ) &
( $PY phase10/run_fix2.py > $L/rerun_fix2.log 2>&1; echo "run_fix2 exit $?" >> $S ) &
( $PY phase10/o7_languages.py > $L/rerun_o7.log 2>&1; echo "o7 exit $?" >> $S ) &
wait
$PY phase10/o1_ablation_paired.py > $L/rerun_o1.log 2>&1; echo "o1 exit $?" >> $S
$PY phase10/o2_grayzone.py > $L/rerun_o2.log 2>&1; echo "o2 exit $?" >> $S
$PY phase10/summarize_r3.py > $L/rerun_summ_r3.log 2>&1; echo "summarize_r3 exit $?" >> $S
$PY phase10/summarize_fresh.py > $L/rerun_summ_fresh.log 2>&1; echo "summarize_fresh exit $?" >> $S
echo "FINISHED $(date -Is)" >> $S
