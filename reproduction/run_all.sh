#!/usr/bin/env bash
# Every result, table and figure of the benchmark paper, from the released outcome banks. CPU only.
set -euo pipefail
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 SOURCE_DATE_EPOCH=1767225600
PY=${PY:-python}
JOBS=${JOBS:-0}                       # processes; 0 = all cores but two
echo "1/8 reference gates";        $PY -m replaygate benchmark --jobs "$JOBS"
echo "2/8 example gate";           $PY -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck --out results/gates/replay_check --jobs "$JOBS" > /dev/null
echo "3/8 sensitivity";            $PY experiments/benchmark/sensitivity.py > /dev/null
echo "4/8 information per run";    $PY experiments/benchmark/information.py
echo "5/8 case study";             $PY experiments/benchmark/case_study.py --jobs "$JOBS" > /dev/null
echo "6/8 robustness";             $PY experiments/benchmark/robustness.py --jobs "$JOBS" > /dev/null
echo "7/8 grading audit";          $PY experiments/benchmark/grading_audit.py analyze > /dev/null
echo "8/8 leaderboard, tables and figures"; $PY reproduction/leaderboard.py; $PY reproduction/generate_tables.py
