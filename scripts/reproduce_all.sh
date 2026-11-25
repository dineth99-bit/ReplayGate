#!/usr/bin/env bash
# Reproduce every result of the paper from the released data, CPU only, in dependency order.
# Steps marked [raw] read the graded raw responses in data/raw/ (separate archive); without it they are skipped and
# the released result files of those steps are used by the steps that follow.
# Every step overwrites its released result files, so `git diff` afterwards shows any difference.
# Logs: logs/<step>.log; exit codes: logs/status.log.
set -u
export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1767225600}   # reproducible PDF metadata
cd "$(dirname "$0")/.."
export CUDA_VISIBLE_DEVICES=""
PY=${PY:-python}
DS="ours belebele mgsm global_mmlu xquad"
mkdir -p logs
S=logs/status.log
echo "start $(date -Is)" > $S
run() {   # run <name> <command...>
  local name=$1; shift
  "$@" > "logs/$name.log" 2>&1; local rc=$?
  echo "$name exit $rc" >> $S; [ $rc -eq 0 ] || echo "FAILED: $name (see logs/$name.log)"
}
if [ -f data/raw/bank_ours.sqlite ]; then RAW=1; else RAW=0; echo "data/raw/ not found: [raw] steps skipped"; fi

# 1. translation review -> template exclusions -> item file with the primary exclusions (Appendix C)
run translation_review $PY experiments/translation_review/compare.py
run import_validation $PY -m replaygate import-validation --items data/items/ours.jsonl \
    --dir results/translation_review/validation/primary --propagate template --out data/items/ours_llmreview_primary.jsonl
run sequential_items $PY experiments/sequential/make_items.py

# 2. main analyses (Sections 5-6, Appendix D.1-D.8)
run main bash experiments/main/run.sh

# 3. robustness (Appendix D.4-D.9) and the frozen label-validation set
for d in $DS; do run robustness_$d $PY experiments/robustness/run_offline.py $d & done
run more_languages $PY experiments/robustness/more_languages.py &
wait
run ablation_paired $PY experiments/robustness/ablation_paired.py
run gray_zone $PY experiments/robustness/gray_zone.py
run robustness_summary $PY experiments/robustness/summarize.py
run validation_set $PY experiments/label_validation/make_set.py

# 4. item-clustered tests, calibration over pool realisations, curation vs suite size (Section 6, D.10, D.11)
for d in $DS; do
  ( run clustered_$d $PY experiments/calibration/clustered_main.py $d
    run pool_sequences_$d $PY experiments/calibration/pool_resampled_seq.py $d
    run curation_$d $PY experiments/curation/run.py $d ) &
done
run pool_aa $PY experiments/calibration/pool_resampled_aa.py &
run weights_check $PY experiments/calibration/weights_check.py &
wait
run clustered_summary $PY experiments/calibration/summarize_clustered.py
run curation_summary $PY experiments/curation/summarize.py

# 5. [raw] independently collected gate runs, second incident fix, label validation, sequential fixes (Sections 7-8)
if [ $RAW = 1 ]; then
  run fresh_runs $PY experiments/fresh_runs/run.py
  run fresh_summary $PY experiments/fresh_runs/summarize.py
  run independent_pools $PY experiments/calibration/independent_pools.py &
  run independent_clustered $PY experiments/calibration/independent_clustered.py &
  run clustered_aa $PY experiments/calibration/clustered_aa.py &
  run second_fix $PY experiments/second_fix/run.py &
  run sequential $PY experiments/sequential/analyze.py &
  wait
  run label_validation $PY experiments/label_validation/validate_labels.py
  run label_validation_clustered env RG_VAL_CLUSTERED=1 $PY experiments/label_validation/validate_labels.py
fi
run certified $PY experiments/calibration/certified.py

# 6. figures
run figures $PY paper/make_figures.py
run figure_cost_miss $PY paper/make_figure_cost_miss.py

echo "finished $(date -Is)" >> $S
if grep -v "exit 0" $S | grep -q exit; then echo "some steps failed:"; grep -v "exit 0" $S | grep exit; exit 1; fi
echo "all steps finished"
