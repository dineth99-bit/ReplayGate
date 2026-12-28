#!/usr/bin/env bash
# Every result, table and figure of the benchmark paper, from the released outcome banks. CPU only.
set -euo pipefail
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 SOURCE_DATE_EPOCH=1767225600
PY=${PY:-python}
JOBS=${JOBS:-0}                       # processes; 0 = all cores but two
echo " 1/12 reference gates";        $PY -m replaygate benchmark --jobs "$JOBS"
echo " 2/12 example gate";           $PY -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck --out results/gates/replay_check --jobs "$JOBS" > /dev/null
echo " 3/12 sensitivity";            $PY experiments/benchmark/sensitivity.py > /dev/null
echo " 4/12 information per run";    $PY experiments/benchmark/information.py
echo " 5/12 case study";             $PY experiments/benchmark/case_study.py --jobs "$JOBS" > /dev/null
echo " 6/12 robustness";             $PY experiments/benchmark/robustness.py --jobs "$JOBS" > /dev/null
echo " 7/12 unseen questions";       $PY experiments/benchmark/unseen_questions.py --jobs "$JOBS" > /dev/null
echo " 8/12 noise of the labels";    $PY experiments/benchmark/label_noise.py > /dev/null
echo " 9/12 repeated responses";     $PY experiments/benchmark/repeated_responses.py > /dev/null
echo "10/12 tests that ignore repeats"; $PY experiments/calibration/pool_resampled_aa.py --out results/benchmark --jobs "$JOBS" > /dev/null
echo "11/12 grading audits";         $PY experiments/benchmark/grading_audit.py analyze > /dev/null; $PY experiments/benchmark/grading_audit_v3.py analyze > /dev/null
echo "12/12 leaderboard, tables and figures"; $PY reproduction/leaderboard.py; $PY reproduction/generate_tables.py
