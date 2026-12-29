#!/usr/bin/env bash
# Every result, table and figure of the benchmark paper, from the released outcome banks. CPU only.
set -euo pipefail
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 SOURCE_DATE_EPOCH=1767225600
PY=${PY:-python}
JOBS=${JOBS:-0}                       # processes; 0 = all cores but two
GATES=results/gates
echo " 1/24 reference gates";             $PY -m replaygate benchmark --jobs "$JOBS"
echo " 2/24 replay + check";              $PY -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck --out $GATES/replay_check --jobs "$JOBS" > /dev/null
echo " 3/24 fixed questions";             $PY -m replaygate benchmark --gate examples/fixed_questions.py:FixedQuestions --out $GATES/fixed_questions --jobs "$JOBS" > /dev/null
echo " 4/24 early stopping";              $PY -m replaygate benchmark --gate examples/early_stopping.py:EarlyStopping --out $GATES/early_stopping --jobs "$JOBS" > /dev/null
echo " 5/24 sensitivity";                 $PY experiments/benchmark/sensitivity.py > /dev/null
echo " 6/24 information per run";         $PY experiments/benchmark/information.py
echo " 7/24 case study";                  $PY experiments/benchmark/case_study.py --jobs "$JOBS" > /dev/null
echo " 8/24 sample of replay + check";    $PY experiments/benchmark/check_sample.py --jobs "$JOBS" > /dev/null
echo " 9/24 alarm of replay + check";     $PY experiments/benchmark/alarm.py --jobs "$JOBS" > /dev/null
echo "10/24 price of early stopping";     $PY experiments/benchmark/early_stopping.py --jobs "$JOBS" > /dev/null
echo "11/24 production volume";           $PY experiments/benchmark/production_volume.py --jobs "$JOBS" > /dev/null
echo "12/24 robustness";                  $PY experiments/benchmark/robustness.py --jobs "$JOBS" > /dev/null
echo "13/24 unseen questions";            $PY experiments/benchmark/unseen_questions.py --jobs "$JOBS" > /dev/null
echo "14/24 noise of the labels";         $PY experiments/benchmark/label_noise.py > /dev/null
echo "15/24 error of a perfect gate";       $PY experiments/benchmark/noise_floor.py > /dev/null
echo "16/24 checks of the labels";        $PY experiments/benchmark/label_checks.py > /dev/null
echo "17/24 harmless transitions";        $PY experiments/benchmark/harmless.py > /dev/null
echo "18/24 shared models";               $PY experiments/benchmark/dependence.py > /dev/null
echo "19/24 repeated responses";          $PY experiments/benchmark/repeated_responses.py > /dev/null
echo "20/24 later runs";                  $PY experiments/benchmark/later_runs.py --jobs "$JOBS" > /dev/null
echo "21/24 tests that ignore repeats";   $PY experiments/calibration/pool_resampled_aa.py --out results/benchmark --jobs "$JOBS" > /dev/null
echo "22/24 prompt track";                $PY experiments/prompt_changes/score.py --jobs "$JOBS" > /dev/null; $PY experiments/prompt_changes/after.py > /dev/null; $PY experiments/prompt_changes/label_changes.py > /dev/null
echo "23/24 grading audits";              $PY experiments/benchmark/grading_audit.py analyze > /dev/null; $PY experiments/benchmark/grading_audit_v3.py analyze > /dev/null
echo "24/24 leaderboard, tables and figures"; $PY reproduction/leaderboard.py; $PY reproduction/generate_tables.py
