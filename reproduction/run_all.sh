#!/usr/bin/env bash
# Every result, table and figure of the benchmark paper, from the released outcome banks. CPU only.
set -euo pipefail
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 SOURCE_DATE_EPOCH=1767225600
PY=${PY:-python}
JOBS=${JOBS:-0}                       # processes; 0 = all cores but two
GATES=results/gates
echo " 1/17 reference gates";          $PY -m replaygate benchmark --jobs "$JOBS"
echo " 2/17 replay + check";           $PY -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck --out $GATES/replay_check --jobs "$JOBS" > /dev/null
echo " 3/17 fixed questions";          $PY -m replaygate benchmark --gate examples/fixed_questions.py:FixedQuestions --out $GATES/fixed_questions --jobs "$JOBS" > /dev/null
echo " 4/17 sensitivity";              $PY experiments/benchmark/sensitivity.py > /dev/null
echo " 5/17 information per run";      $PY experiments/benchmark/information.py
echo " 6/17 case study";               $PY experiments/benchmark/case_study.py --jobs "$JOBS" > /dev/null
echo " 7/17 sample of replay + check"; $PY experiments/benchmark/check_sample.py --jobs "$JOBS" > /dev/null
echo " 8/17 robustness";               $PY experiments/benchmark/robustness.py --jobs "$JOBS" > /dev/null
echo " 9/17 unseen questions";         $PY experiments/benchmark/unseen_questions.py --jobs "$JOBS" > /dev/null
echo "10/17 noise of the labels";      $PY experiments/benchmark/label_noise.py > /dev/null
echo "11/17 checks of the labels";     $PY experiments/benchmark/label_checks.py > /dev/null
echo "12/17 shared models";            $PY experiments/benchmark/dependence.py > /dev/null
echo "13/17 repeated responses";       $PY experiments/benchmark/repeated_responses.py > /dev/null
echo "14/17 later runs";               $PY experiments/benchmark/later_runs.py --jobs "$JOBS" > /dev/null
echo "15/17 tests that ignore repeats"; $PY experiments/calibration/pool_resampled_aa.py --out results/benchmark --jobs "$JOBS" > /dev/null
echo "16/17 grading audits";           $PY experiments/benchmark/grading_audit.py analyze > /dev/null; $PY experiments/benchmark/grading_audit_v3.py analyze > /dev/null
echo "17/17 leaderboard, tables and figures"; $PY reproduction/leaderboard.py; $PY reproduction/generate_tables.py
