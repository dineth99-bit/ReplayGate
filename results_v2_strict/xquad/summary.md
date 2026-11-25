# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.008 | 0.012 | -0.007 | 0.002 | -0.018 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.040 | -0.050 | -0.010 | 0.010 | 0.023 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.340 | 0.362 | 0.170 | 0.107 | 0.605 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.081 | 0.087 | 0.003 | 0.070 | 0.148 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.129 | 0.152 | 0.043 | 0.003 | 0.047 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.048 | 0.045 | 0.052 | 0.020 | 0.143 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.043 | -0.040 | -0.097 | -0.043 | -0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.020 | -0.022 | -0.015 | -0.010 | -0.002 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.035 | 0.047 | 0.027 | -0.027 | -0.083 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.069 | -0.073 | -0.093 | -0.033 | 0.002 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.034 | 0.027 | 0.000 | 0.085 | 0.165 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.062 | 0.067 | 0.022 | 0.065 | 0.055 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.129 | -0.152 | -0.043 | -0.003 | -0.047 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | -0.081 | -0.107 | 0.008 | 0.017 | 0.097 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.001 | 0.003 | -0.015 | -0.002 | -0.008 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.017 | 0.023 | -0.083 | 0.023 | 0.093 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | -0.011 | -0.038 | 0.120 | 0.108 | 0.103 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.079 | 0.088 | -0.015 | 0.122 | 0.013 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.048 | -0.045 | -0.052 | -0.020 | -0.143 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | 0.081 | 0.107 | -0.008 | -0.017 | -0.097 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.050 | 0.053 | 0.052 | 0.017 | 0.038 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.043 | 0.040 | 0.097 | 0.043 | 0.007 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.002 | 0.000 | -0.010 | 0.000 | -0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.049 | -0.060 | -0.040 | 0.010 | 0.060 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.313 | 0.330 | 0.170 | 0.080 | 0.620 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.080 | 0.080 | 0.030 | 0.070 | 0.190 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.119 | 0.140 | 0.030 | -0.010 | 0.070 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.048 | 0.050 | 0.030 | 0.000 | 0.120 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.065 | -0.070 | -0.070 | -0.050 | 0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.033 | -0.040 | 0.000 | 0.010 | -0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.033 | 0.040 | 0.040 | 0.010 | -0.090 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.074 | -0.080 | -0.080 | -0.020 | -0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.035 | 0.030 | -0.010 | 0.090 | 0.150 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.097 | 0.110 | 0.010 | 0.070 | 0.040 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.119 | -0.140 | -0.030 | 0.010 | -0.070 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | -0.071 | -0.090 | 0.000 | 0.010 | 0.050 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.010 | 0.010 | 0.020 | -0.010 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | -0.009 | -0.010 | -0.050 | 0.020 | 0.040 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | -0.071 | -0.110 | 0.110 | 0.070 | 0.140 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.074 | 0.080 | 0.010 | 0.110 | 0.020 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.048 | -0.050 | -0.030 | 0.000 | -0.120 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | 0.071 | 0.090 | 0.000 | -0.010 | -0.050 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.060 | 0.070 | 0.020 | 0.010 | 0.010 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.065 | 0.070 | 0.070 | 0.050 | -0.020 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.334 | 0.314 | 0.355 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.006 | 0.003 | 0.010 | 2000 |
| t | G0_raw_stale | random | 0.238 | 0.220 | 0.257 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 0.999 | 0.996 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.025 | 0.019 | 0.032 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.013 | 0.009 | 0.020 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.900 | 0.886 | 0.912 | 2000 |
| t | G2_fresh_replay | amplified | 0.017 | 0.012 | 0.023 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.036 | 0.029 | 0.046 | 2000 |
| t | G2_fresh_replay | random | 0.024 | 0.018 | 0.032 | 2000 |
| t | G2_fresh_replay | replay | 0.026 | 0.020 | 0.034 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.007 | 0.005 | 0.012 | 2000 |
| t | G3L_per_language | - | 0.099 | 0.087 | 0.113 | 2000 |
| t | G3_representative | - | 0.045 | 0.037 | 0.056 | 2000 |
| t | G4_stratified | - | 0.009 | 0.006 | 0.014 | 2000 |
| t | G4_stratified_anytime | - | 0.002 | 0.001 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.021 | 0.015 | 0.028 | 2000 |
| t0 | G0_raw_stale | amplified | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | random | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | amplified | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | random | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G2_fresh_replay | amplified | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G2_fresh_replay | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G2_fresh_replay | random | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.002 | 2000 |

## Power on releases worse overall (cluster bootstrap over pairs)

| mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.930 | 0.853 | 0.991 | 12 | 1200 |
| t | G0_raw_stale | cross_rendered | 0.308 | 0.110 | 0.525 | 12 | 1200 |
| t | G0_raw_stale | random | 0.878 | 0.738 | 0.975 | 12 | 1200 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G1_stale_mcnemar | amplified | 0.575 | 0.362 | 0.777 | 12 | 1200 |
| t | G1_stale_mcnemar | cross_rendered | 0.090 | 0.000 | 0.257 | 12 | 1200 |
| t | G1_stale_mcnemar | random | 0.498 | 0.288 | 0.695 | 12 | 1200 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G2_fresh_replay | amplified | 0.508 | 0.287 | 0.733 | 12 | 1200 |
| t | G2_fresh_replay | cross_rendered | 0.301 | 0.099 | 0.518 | 12 | 1200 |
| t | G2_fresh_replay | random | 0.488 | 0.267 | 0.699 | 12 | 1200 |
| t | G2_fresh_replay | replay | 0.001 | 0.000 | 0.003 | 12 | 1200 |
| t | G2_fresh_replay | replay_fixed | 0.740 | 0.517 | 0.929 | 12 | 1200 |
| t | G3L_per_language | - | 0.958 | 0.883 | 1.000 | 12 | 1200 |
| t | G3_representative | - | 0.900 | 0.747 | 1.000 | 12 | 1200 |
| t | G4_stratified | - | 0.921 | 0.776 | 1.000 | 12 | 1200 |
| t | G4_stratified_anytime | - | 0.820 | 0.637 | 0.962 | 12 | 1200 |
| t | G4_stratified_fixed_alpha | - | 0.942 | 0.829 | 1.000 | 12 | 1200 |
| t0 | G0_raw_stale | amplified | 0.908 | 0.729 | 1.000 | 11 | 1100 |
| t0 | G0_raw_stale | cross_rendered | 0.399 | 0.140 | 0.676 | 11 | 1100 |
| t0 | G0_raw_stale | random | 0.956 | 0.900 | 0.995 | 11 | 1100 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | amplified | 0.301 | 0.056 | 0.574 | 11 | 1100 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.182 | 0.000 | 0.455 | 11 | 1100 |
| t0 | G1_stale_mcnemar | random | 0.509 | 0.306 | 0.725 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G2_fresh_replay | amplified | 0.301 | 0.056 | 0.574 | 11 | 1100 |
| t0 | G2_fresh_replay | cross_rendered | 0.182 | 0.000 | 0.455 | 11 | 1100 |
| t0 | G2_fresh_replay | random | 0.509 | 0.306 | 0.725 | 11 | 1100 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G3L_per_language | - | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G3_representative | - | 0.985 | 0.961 | 1.000 | 11 | 1100 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G4_stratified_anytime | - | 0.920 | 0.848 | 0.979 | 11 | 1100 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 11 | 1100 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.149 | 0.039 | 0.279 | 20 | 2000 |
| population | t | G0_raw_stale | cross_rendered | 0.420 | 0.235 | 0.609 | 20 | 2000 |
| population | t | G0_raw_stale | random | 0.127 | 0.032 | 0.247 | 20 | 2000 |
| population | t | G0_raw_stale | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G0_raw_stale | replay_fixed | 0.400 | 0.200 | 0.600 | 20 | 2000 |
| population | t | G1_stale_mcnemar | amplified | 0.293 | 0.137 | 0.465 | 20 | 2000 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.546 | 0.346 | 0.746 | 20 | 2000 |
| population | t | G1_stale_mcnemar | random | 0.318 | 0.171 | 0.486 | 20 | 2000 |
| population | t | G1_stale_mcnemar | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.397 | 0.200 | 0.600 | 20 | 2000 |
| population | t | G2_fresh_replay | amplified | 0.320 | 0.168 | 0.484 | 20 | 2000 |
| population | t | G2_fresh_replay | cross_rendered | 0.436 | 0.251 | 0.635 | 20 | 2000 |
| population | t | G2_fresh_replay | random | 0.315 | 0.162 | 0.488 | 20 | 2000 |
| population | t | G2_fresh_replay | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G2_fresh_replay | replay_fixed | 0.394 | 0.219 | 0.573 | 20 | 2000 |
| population | t | G3L_per_language | - | 0.192 | 0.066 | 0.343 | 20 | 2000 |
| population | t | G3_representative | - | 0.060 | 0.000 | 0.163 | 20 | 2000 |
| population | t | G4_stratified | - | 0.208 | 0.068 | 0.360 | 20 | 2000 |
| population | t | G4_stratified_anytime | - | 0.166 | 0.054 | 0.305 | 20 | 2000 |
| population | t | G4_stratified_fixed_alpha | - | 0.218 | 0.079 | 0.364 | 20 | 2000 |
| population | t0 | G0_raw_stale | amplified | 0.096 | 0.001 | 0.238 | 21 | 2100 |
| population | t0 | G0_raw_stale | cross_rendered | 0.315 | 0.146 | 0.510 | 21 | 2100 |
| population | t0 | G0_raw_stale | random | 0.042 | 0.008 | 0.088 | 21 | 2100 |
| population | t0 | G0_raw_stale | replay | 0.524 | 0.333 | 0.715 | 21 | 2100 |
| population | t0 | G0_raw_stale | replay_fixed | 0.474 | 0.279 | 0.667 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | amplified | 0.366 | 0.190 | 0.590 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.429 | 0.238 | 0.667 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | random | 0.257 | 0.114 | 0.425 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | replay | 0.524 | 0.333 | 0.715 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.381 | 0.190 | 0.571 | 21 | 2100 |
| population | t0 | G2_fresh_replay | amplified | 0.366 | 0.190 | 0.590 | 21 | 2100 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.429 | 0.238 | 0.667 | 21 | 2100 |
| population | t0 | G2_fresh_replay | random | 0.257 | 0.114 | 0.425 | 21 | 2100 |
| population | t0 | G2_fresh_replay | replay | 0.524 | 0.333 | 0.715 | 21 | 2100 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.381 | 0.190 | 0.571 | 21 | 2100 |
| population | t0 | G3L_per_language | - | 0.156 | 0.042 | 0.294 | 21 | 2100 |
| population | t0 | G3_representative | - | 0.010 | 0.001 | 0.023 | 21 | 2100 |
| population | t0 | G4_stratified | - | 0.357 | 0.176 | 0.550 | 21 | 2100 |
| population | t0 | G4_stratified_anytime | - | 0.105 | 0.029 | 0.211 | 21 | 2100 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.376 | 0.188 | 0.568 | 21 | 2100 |
| any_language | t | G0_raw_stale | amplified | 0.105 | 0.027 | 0.212 | 19 | 1900 |
| any_language | t | G0_raw_stale | cross_rendered | 0.589 | 0.396 | 0.772 | 19 | 1900 |
| any_language | t | G0_raw_stale | random | 0.180 | 0.058 | 0.324 | 19 | 1900 |
| any_language | t | G0_raw_stale | replay | 0.789 | 0.579 | 0.947 | 19 | 1900 |
| any_language | t | G0_raw_stale | replay_fixed | 0.211 | 0.053 | 0.421 | 19 | 1900 |
| any_language | t | G1_stale_mcnemar | amplified | 0.386 | 0.209 | 0.564 | 19 | 1900 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.733 | 0.526 | 0.895 | 19 | 1900 |
| any_language | t | G1_stale_mcnemar | random | 0.458 | 0.285 | 0.634 | 19 | 1900 |
| any_language | t | G1_stale_mcnemar | replay | 0.789 | 0.579 | 0.947 | 19 | 1900 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.207 | 0.053 | 0.412 | 19 | 1900 |
| any_language | t | G2_fresh_replay | amplified | 0.444 | 0.261 | 0.623 | 19 | 1900 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.582 | 0.386 | 0.771 | 19 | 1900 |
| any_language | t | G2_fresh_replay | random | 0.473 | 0.293 | 0.651 | 19 | 1900 |
| any_language | t | G2_fresh_replay | replay | 0.789 | 0.581 | 0.947 | 19 | 1900 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.298 | 0.132 | 0.488 | 19 | 1900 |
| any_language | t | G3L_per_language | - | 0.061 | 0.015 | 0.121 | 19 | 1900 |
| any_language | t | G3_representative | - | 0.221 | 0.063 | 0.409 | 19 | 1900 |
| any_language | t | G4_stratified | - | 0.128 | 0.028 | 0.255 | 19 | 1900 |
| any_language | t | G4_stratified_anytime | - | 0.212 | 0.081 | 0.364 | 19 | 1900 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.119 | 0.031 | 0.231 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | amplified | 0.222 | 0.057 | 0.441 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.589 | 0.378 | 0.798 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | random | 0.226 | 0.071 | 0.410 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay | 0.833 | 0.667 | 0.944 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.167 | 0.056 | 0.333 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.649 | 0.444 | 0.837 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.722 | 0.500 | 0.889 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | random | 0.522 | 0.328 | 0.711 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.833 | 0.667 | 0.944 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.111 | 0.000 | 0.278 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | amplified | 0.649 | 0.444 | 0.837 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.722 | 0.500 | 0.889 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | random | 0.522 | 0.328 | 0.711 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay | 0.833 | 0.667 | 0.944 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.111 | 0.000 | 0.278 | 18 | 1800 |
| any_language | t0 | G3L_per_language | - | 0.056 | 0.003 | 0.129 | 18 | 1800 |
| any_language | t0 | G3_representative | - | 0.233 | 0.063 | 0.447 | 18 | 1800 |
| any_language | t0 | G4_stratified | - | 0.106 | 0.000 | 0.251 | 18 | 1800 |
| any_language | t0 | G4_stratified_anytime | - | 0.198 | 0.063 | 0.353 | 18 | 1800 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.112 | 0.001 | 0.276 | 18 | 1800 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.070 | 0.009 | 0.147 | 12 | 1200 |
| en | t | G0_raw_stale | cross_rendered | 0.692 | 0.475 | 0.890 | 12 | 1200 |
| en | t | G0_raw_stale | random | 0.123 | 0.025 | 0.262 | 12 | 1200 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| en | t | G1_stale_mcnemar | amplified | 0.425 | 0.223 | 0.638 | 12 | 1200 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.910 | 0.743 | 1.000 | 12 | 1200 |
| en | t | G1_stale_mcnemar | random | 0.503 | 0.305 | 0.712 | 12 | 1200 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| en | t | G2_fresh_replay | amplified | 0.492 | 0.267 | 0.713 | 12 | 1200 |
| en | t | G2_fresh_replay | cross_rendered | 0.699 | 0.482 | 0.901 | 12 | 1200 |
| en | t | G2_fresh_replay | random | 0.512 | 0.301 | 0.733 | 12 | 1200 |
| en | t | G2_fresh_replay | replay | 0.999 | 0.998 | 1.000 | 12 | 1200 |
| en | t | G2_fresh_replay | replay_fixed | 0.260 | 0.071 | 0.483 | 12 | 1200 |
| en | t | G3L_per_language | - | 0.043 | 0.000 | 0.117 | 12 | 1200 |
| en | t | G3_representative | - | 0.100 | 0.000 | 0.253 | 12 | 1200 |
| en | t | G4_stratified | - | 0.079 | 0.000 | 0.224 | 12 | 1200 |
| en | t | G4_stratified_anytime | - | 0.180 | 0.038 | 0.363 | 12 | 1200 |
| en | t | G4_stratified_fixed_alpha | - | 0.058 | 0.000 | 0.171 | 12 | 1200 |
| en | t0 | G0_raw_stale | amplified | 0.092 | 0.000 | 0.271 | 11 | 1100 |
| en | t0 | G0_raw_stale | cross_rendered | 0.601 | 0.324 | 0.860 | 11 | 1100 |
| en | t0 | G0_raw_stale | random | 0.044 | 0.005 | 0.100 | 11 | 1100 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | amplified | 0.699 | 0.426 | 0.944 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.818 | 0.545 | 1.000 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | random | 0.491 | 0.275 | 0.694 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G2_fresh_replay | amplified | 0.699 | 0.426 | 0.944 | 11 | 1100 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.818 | 0.545 | 1.000 | 11 | 1100 |
| en | t0 | G2_fresh_replay | random | 0.491 | 0.275 | 0.694 | 11 | 1100 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G3_representative | - | 0.015 | 0.000 | 0.039 | 11 | 1100 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G4_stratified_anytime | - | 0.080 | 0.021 | 0.152 | 11 | 1100 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| es | t | G0_raw_stale | amplified | 0.046 | 0.000 | 0.124 | 8 | 800 |
| es | t | G0_raw_stale | cross_rendered | 0.789 | 0.540 | 0.961 | 8 | 800 |
| es | t | G0_raw_stale | random | 0.133 | 0.019 | 0.319 | 8 | 800 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | amplified | 0.424 | 0.212 | 0.665 | 8 | 800 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.875 | 0.625 | 1.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | random | 0.480 | 0.258 | 0.715 | 8 | 800 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G2_fresh_replay | amplified | 0.525 | 0.293 | 0.741 | 8 | 800 |
| es | t | G2_fresh_replay | cross_rendered | 0.745 | 0.496 | 0.944 | 8 | 800 |
| es | t | G2_fresh_replay | random | 0.490 | 0.246 | 0.749 | 8 | 800 |
| es | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G2_fresh_replay | replay_fixed | 0.087 | 0.003 | 0.188 | 8 | 800 |
| es | t | G3L_per_language | - | 0.007 | 0.000 | 0.022 | 8 | 800 |
| es | t | G3_representative | - | 0.166 | 0.000 | 0.416 | 8 | 800 |
| es | t | G4_stratified | - | 0.004 | 0.000 | 0.011 | 8 | 800 |
| es | t | G4_stratified_anytime | - | 0.114 | 0.013 | 0.281 | 8 | 800 |
| es | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t0 | G0_raw_stale | amplified | 0.003 | 0.000 | 0.009 | 7 | 700 |
| es | t0 | G0_raw_stale | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | random | 0.146 | 0.003 | 0.337 | 7 | 700 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | amplified | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | random | 0.484 | 0.211 | 0.786 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | amplified | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | random | 0.484 | 0.211 | 0.786 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3_representative | - | 0.149 | 0.001 | 0.433 | 7 | 700 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G4_stratified_anytime | - | 0.090 | 0.006 | 0.207 | 7 | 700 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | amplified | 0.045 | 0.000 | 0.135 | 8 | 800 |
| zh | t | G0_raw_stale | cross_rendered | 0.557 | 0.295 | 0.810 | 8 | 800 |
| zh | t | G0_raw_stale | random | 0.079 | 0.016 | 0.164 | 8 | 800 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| zh | t | G1_stale_mcnemar | amplified | 0.229 | 0.069 | 0.441 | 8 | 800 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.865 | 0.615 | 1.000 | 8 | 800 |
| zh | t | G1_stale_mcnemar | random | 0.494 | 0.251 | 0.736 | 8 | 800 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| zh | t | G2_fresh_replay | amplified | 0.353 | 0.124 | 0.614 | 8 | 800 |
| zh | t | G2_fresh_replay | cross_rendered | 0.595 | 0.324 | 0.853 | 8 | 800 |
| zh | t | G2_fresh_replay | random | 0.514 | 0.259 | 0.761 | 8 | 800 |
| zh | t | G2_fresh_replay | replay | 0.999 | 0.996 | 1.000 | 8 | 800 |
| zh | t | G2_fresh_replay | replay_fixed | 0.180 | 0.003 | 0.422 | 8 | 800 |
| zh | t | G3L_per_language | - | 0.062 | 0.000 | 0.172 | 8 | 800 |
| zh | t | G3_representative | - | 0.274 | 0.041 | 0.565 | 8 | 800 |
| zh | t | G4_stratified | - | 0.106 | 0.000 | 0.319 | 8 | 800 |
| zh | t | G4_stratified_anytime | - | 0.245 | 0.046 | 0.482 | 8 | 800 |
| zh | t | G4_stratified_fixed_alpha | - | 0.081 | 0.000 | 0.244 | 8 | 800 |
| zh | t0 | G0_raw_stale | amplified | 0.003 | 0.000 | 0.009 | 7 | 700 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.373 | 0.087 | 0.719 | 7 | 700 |
| zh | t0 | G0_raw_stale | random | 0.100 | 0.000 | 0.294 | 7 | 700 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.527 | 0.143 | 0.867 | 7 | 700 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| zh | t0 | G1_stale_mcnemar | random | 0.384 | 0.137 | 0.639 | 7 | 700 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t0 | G2_fresh_replay | amplified | 0.527 | 0.143 | 0.867 | 7 | 700 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| zh | t0 | G2_fresh_replay | random | 0.384 | 0.137 | 0.639 | 7 | 700 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t0 | G3_representative | - | 0.161 | 0.000 | 0.447 | 7 | 700 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t0 | G4_stratified_anytime | - | 0.027 | 0.003 | 0.070 | 7 | 700 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| hi | t | G0_raw_stale | amplified | 0.130 | 0.011 | 0.295 | 11 | 1100 |
| hi | t | G0_raw_stale | cross_rendered | 0.691 | 0.456 | 0.896 | 11 | 1100 |
| hi | t | G0_raw_stale | random | 0.219 | 0.033 | 0.428 | 11 | 1100 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | amplified | 0.460 | 0.235 | 0.684 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.902 | 0.720 | 1.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | random | 0.532 | 0.327 | 0.739 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t | G2_fresh_replay | amplified | 0.497 | 0.283 | 0.716 | 11 | 1100 |
| hi | t | G2_fresh_replay | cross_rendered | 0.710 | 0.485 | 0.903 | 11 | 1100 |
| hi | t | G2_fresh_replay | random | 0.532 | 0.312 | 0.758 | 11 | 1100 |
| hi | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G2_fresh_replay | replay_fixed | 0.175 | 0.004 | 0.376 | 11 | 1100 |
| hi | t | G3L_per_language | - | 0.065 | 0.000 | 0.149 | 11 | 1100 |
| hi | t | G3_representative | - | 0.351 | 0.091 | 0.624 | 11 | 1100 |
| hi | t | G4_stratified | - | 0.136 | 0.000 | 0.314 | 11 | 1100 |
| hi | t | G4_stratified_anytime | - | 0.275 | 0.067 | 0.502 | 11 | 1100 |
| hi | t | G4_stratified_fixed_alpha | - | 0.104 | 0.000 | 0.237 | 11 | 1100 |
| hi | t0 | G0_raw_stale | amplified | 0.299 | 0.000 | 0.598 | 10 | 1000 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.649 | 0.355 | 0.900 | 10 | 1000 |
| hi | t0 | G0_raw_stale | random | 0.363 | 0.102 | 0.636 | 10 | 1000 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.669 | 0.369 | 0.900 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.800 | 0.500 | 1.000 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | random | 0.590 | 0.322 | 0.842 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | amplified | 0.669 | 0.369 | 0.900 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.800 | 0.500 | 1.000 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | random | 0.590 | 0.322 | 0.842 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G3L_per_language | - | 0.098 | 0.000 | 0.220 | 10 | 1000 |
| hi | t0 | G3_representative | - | 0.414 | 0.127 | 0.713 | 10 | 1000 |
| hi | t0 | G4_stratified | - | 0.021 | 0.000 | 0.063 | 10 | 1000 |
| hi | t0 | G4_stratified_anytime | - | 0.301 | 0.070 | 0.541 | 10 | 1000 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.006 | 0.000 | 0.018 | 10 | 1000 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.062 | 0.917 | False | 0.827 | 0.062 |
| t | qwen3-8b | qwen3-8b-q8 | 0.388 | 0.859 | 0.060 | 0.938 | False | 0.858 | 0.058 |
| t | qwen3-8b | qwen3-8b-q4 | 0.362 | 0.867 | 0.069 | 0.916 | False | 0.869 | 0.068 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.714 | 0.939 | 0.309 | 0.991 | False | 0.939 | 0.291 |
| t | qwen3-8b | qwen3-8b-k2 | 0.447 | 0.890 | 0.063 | 0.957 | False | 0.891 | 0.058 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.500 | 0.859 | 0.097 | 0.959 | False | 0.858 | 0.102 |
| t | qwen3-8b | llama31-8b-bf16 | 0.444 | 0.723 | 0.212 | 0.848 | False | 0.722 | 0.213 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.343 | 0.811 | 0.067 | 0.921 | False | 0.812 | 0.066 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.500 | 0.859 | 0.108 | 0.959 | False | 0.861 | 0.106 |
| t | gemma3-12b | gemma3-12b-q8 | 0.482 | 0.864 | 0.094 | 0.952 | False | 0.863 | 0.090 |
| t | gemma3-12b | gemma3-12b-q4 | 0.543 | 0.866 | 0.106 | 0.971 | False | 0.866 | 0.110 |
| t | gemma3-12b | gemma3-12b-qat | 0.424 | 0.789 | 0.127 | 0.942 | False | 0.789 | 0.128 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.550 | 0.883 | 0.110 | 0.976 | False | 0.880 | 0.116 |
| t | gemma3-12b | gemma3-12b-k2 | 0.586 | 0.896 | 0.133 | 0.965 | False | 0.896 | 0.131 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.074 | 0.917 | False | 0.823 | 0.078 |
| t | gemma3-12b | llama31-8b-bf16 | 0.444 | 0.723 | 0.251 | 0.848 | False | 0.725 | 0.252 |
| t | llama31-8b | llama31-8b-bf16 | 0.444 | 0.723 | 0.234 | 0.848 | False | 0.723 | 0.234 |
| t | llama31-8b | llama31-8b-q8 | 0.419 | 0.700 | 0.194 | 0.899 | False | 0.700 | 0.194 |
| t | llama31-8b | llama31-8b-q4 | 0.453 | 0.688 | 0.242 | 0.884 | False | 0.692 | 0.246 |
| t | llama31-8b | llama32-3b-bf16 | 0.412 | 0.695 | 0.271 | 0.815 | False | 0.698 | 0.268 |
| t | llama31-8b | llama31-8b-k2 | 0.533 | 0.815 | 0.199 | 0.905 | False | 0.818 | 0.194 |
| t | llama31-8b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.057 | 0.917 | False | 0.827 | 0.055 |
| t | llama31-8b | gemma3-12b-bf16 | 0.500 | 0.859 | 0.084 | 0.959 | False | 0.859 | 0.087 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.343 | 0.811 | 0.154 | 0.921 | False | 0.812 | 0.153 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.419 | 0.731 | 0.166 | 0.863 | False | 0.729 | 0.164 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.111 | 0.917 | False | 0.826 | 0.111 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.392 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.344 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.707 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.473 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.512 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.442 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.328 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.512 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.480 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.545 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.439 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.548 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.609 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.442 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.442 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.451 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.432 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.371 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.515 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.512 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.328 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.388 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.140 | 0.118 | 0.166 | 800 | 0.024 | 0.020 | 0.029 | 4865 | 0.282 | 322.757 |
| t | G2_fresh_replay | replay_fixed | 0.099 | 0.080 | 0.121 | 800 | 0.017 | 0.013 | 0.021 | 4865 | 0.795 | 256.578 |
| t | G3L_per_language | - | 0.445 | 0.411 | 0.480 | 800 | 0.095 | 0.087 | 0.104 | 4865 | 0.982 | 4000.000 |
| t | G3_representative | - | 0.247 | 0.219 | 0.279 | 800 | 0.045 | 0.040 | 0.052 | 4865 | 0.926 | 4000.000 |
| t | G4_stratified | - | 0.006 | 0.003 | 0.015 | 800 | 0.001 | 0.000 | 0.002 | 4865 | 0.934 | 4126.568 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.009 | 800 | 0.000 | 0.000 | 0.001 | 4865 | 0.753 | 3131.814 |
| t | G4_stratified_fixed_alpha | - | 0.106 | 0.087 | 0.130 | 800 | 0.019 | 0.016 | 0.023 | 4865 | 0.984 | 4100.625 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.164 | 275.704 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.901 | 179.638 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.996 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.986 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.940 | 4083.281 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.795 | 3130.096 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4738 | 0.995 | 4070.566 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.064 | 0.144 | 0.596 | 1.000 | 18 |
| t | replay | 100 | 99.998 | 0.040 | 0.140 | 0.598 | 0.998 | 18 |
| t | replay | 200 | 137.392 | 0.030 | 0.139 | 0.600 | 1.000 | 18 |
| t | replay | 400 | 137.241 | 0.029 | 0.138 | 0.599 | 1.000 | 18 |
| t | replay | 800 | 137.172 | 0.031 | 0.140 | 0.599 | 0.999 | 18 |
| t | replay | 1600 | 143.590 | 0.030 | 0.138 | 0.599 | 0.999 | 18 |
| t | replay_fixed | 50 | 49.993 | 0.070 | 0.192 | 0.361 | 1.000 | 18 |
| t | replay_fixed | 100 | 85.419 | 0.052 | 0.188 | 0.368 | 1.000 | 18 |
| t | replay_fixed | 200 | 95.948 | 0.050 | 0.188 | 0.391 |  | 18 |
| t | replay_fixed | 400 | 95.784 | 0.050 | 0.187 | 0.399 | 1.000 | 18 |
| t | replay_fixed | 800 | 95.788 | 0.050 | 0.188 | 0.385 |  | 18 |
| t | replay_fixed | 1600 | 102.031 | 0.049 | 0.186 | 0.398 |  | 18 |
| t0 | replay | 50 | 50.000 | 0.045 | 0.258 | 0.524 | 1.000 | 18 |
| t0 | replay | 100 | 99.532 | 0.021 | 0.260 | 0.524 | 1.000 | 18 |
| t0 | replay | 200 | 122.029 | 0.012 | 0.259 | 0.524 | 1.000 | 18 |
| t0 | replay | 400 | 121.980 | 0.012 | 0.259 | 0.524 | 1.000 | 18 |
| t0 | replay | 800 | 121.914 | 0.012 | 0.260 | 0.524 | 1.000 | 18 |
| t0 | replay | 1600 | 126.055 | 0.010 | 0.259 | 0.524 | 1.000 | 18 |
| t0 | replay_fixed | 50 | 49.512 | 0.044 | 0.320 | 0.362 |  | 18 |
| t0 | replay_fixed | 100 | 72.672 | 0.033 | 0.320 | 0.381 |  | 18 |
| t0 | replay_fixed | 200 | 80.770 | 0.031 | 0.320 | 0.381 |  | 18 |
| t0 | replay_fixed | 400 | 80.911 | 0.030 | 0.320 | 0.381 |  | 18 |
| t0 | replay_fixed | 800 | 80.752 | 0.030 | 0.320 | 0.381 |  | 18 |
| t0 | replay_fixed | 1600 | 85.055 | 0.028 | 0.319 | 0.381 |  | 18 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 480 | 0.357 |
| t | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.357 |
| t | 0.500 | G2_fresh_replay | zh | 0.998 | 0.994 | 1.000 | 8 | 480 | 0.357 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.004 | 0.000 | 0.013 | 8 | 480 | 0.357 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.107 | 0.000 | 0.255 | 10 | 660 | 0.357 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.081 | 0.000 | 0.244 | 8 | 480 | 0.357 |
| t | 0.700 | G2_fresh_replay | es | 0.998 | 0.994 | 1.000 | 8 | 480 | 0.365 |
| t | 0.700 | G2_fresh_replay | hi | 0.998 | 0.995 | 1.000 | 10 | 660 | 0.365 |
| t | 0.700 | G2_fresh_replay | zh | 0.996 | 0.992 | 1.000 | 8 | 480 | 0.365 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 480 | 0.365 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.098 | 0.000 | 0.233 | 10 | 660 | 0.365 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.073 | 0.000 | 0.219 | 8 | 480 | 0.365 |
| t | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 480 | 0.449 |
| t | 0.900 | G2_fresh_replay | hi | 0.997 | 0.992 | 1.000 | 10 | 660 | 0.449 |
| t | 0.900 | G2_fresh_replay | zh | 0.996 | 0.992 | 1.000 | 8 | 480 | 0.449 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 480 | 0.449 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.128 | 0.000 | 0.295 | 10 | 660 | 0.449 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.092 | 0.000 | 0.275 | 8 | 480 | 0.449 |
| t | 0.970 | G2_fresh_replay | es | 0.998 | 0.994 | 1.000 | 8 | 480 | 0.652 |
| t | 0.970 | G2_fresh_replay | hi | 0.998 | 0.995 | 1.000 | 10 | 660 | 0.652 |
| t | 0.970 | G2_fresh_replay | zh | 0.996 | 0.992 | 1.000 | 8 | 480 | 0.652 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 480 | 0.652 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.129 | 0.000 | 0.309 | 10 | 660 | 0.652 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.075 | 0.000 | 0.225 | 8 | 480 | 0.652 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.360 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.360 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.360 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.360 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.360 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.360 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.364 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.364 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.364 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.364 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.364 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.364 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.433 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.433 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.433 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.433 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.028 | 0.000 | 0.083 | 9 | 600 | 0.433 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.433 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.628 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.628 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.628 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.005 | 0.000 | 0.014 | 7 | 420 | 0.628 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.083 | 0.000 | 0.250 | 9 | 600 | 0.628 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.628 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.162 | 0.020 | 0.343 | 11 | 480 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | es | 0.225 | 0.028 | 0.500 | 8 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | hi | 0.347 | 0.107 | 0.610 | 10 | 440 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | zh | 0.319 | 0.072 | 0.600 | 8 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | en | 0.105 | 0.000 | 0.245 | 11 | 480 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | es | 0.172 | 0.003 | 0.425 | 8 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | hi | 0.328 | 0.100 | 0.600 | 10 | 440 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | zh | 0.266 | 0.044 | 0.531 | 8 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 4000 |  | en | 0.075 | 0.000 | 0.211 | 11 | 480 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | es | 0.134 | 0.000 | 0.384 | 8 | 320 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | hi | 0.325 | 0.100 | 0.600 | 10 | 440 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | zh | 0.228 | 0.009 | 0.500 | 8 | 320 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | en | 0.043 | 0.000 | 0.125 | 11 | 480 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 8000 |  | es | 0.128 | 0.000 | 0.378 | 8 | 320 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 8000 |  | hi | 0.295 | 0.090 | 0.545 | 10 | 440 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 8000 |  | zh | 0.184 | 0.003 | 0.434 | 8 | 320 | 0.069 | 0.039 | 0.119 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.114 | 0.000 | 0.291 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.019 | 0.000 | 0.056 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.185 | 0.000 | 0.455 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.113 | 0.000 | 0.338 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.125 | 0.007 | 0.307 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.038 | 0.000 | 0.106 | 8 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.182 | 0.000 | 0.437 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.119 | 0.000 | 0.356 | 8 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.135 | 0.000 | 0.318 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.034 | 0.000 | 0.103 | 8 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.170 | 0.000 | 0.417 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.109 | 0.000 | 0.328 | 8 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.086 | 0.000 | 0.257 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.191 | 0.000 | 0.469 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.116 | 0.000 | 0.347 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.086 | 0.000 | 0.252 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.003 | 0.000 | 0.009 | 8 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.148 | 0.000 | 0.352 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.113 | 0.000 | 0.338 | 8 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.084 | 0.000 | 0.239 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.003 | 0.000 | 0.009 | 8 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.135 | 0.000 | 0.323 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.103 | 0.000 | 0.309 | 8 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.068 | 0.000 | 0.205 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.151 | 0.000 | 0.375 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.094 | 0.000 | 0.281 | 8 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.055 | 0.000 | 0.164 | 11 | 480 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 320 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.086 | 0.000 | 0.207 | 10 | 440 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.075 | 0.000 | 0.225 | 8 | 320 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.036 | 0.000 | 0.105 | 11 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.003 | 0.000 | 0.009 | 8 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.060 | 0.000 | 0.143 | 10 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.047 | 0.000 | 0.141 | 8 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.036 | 0.000 | 0.109 | 11 | 480 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.068 | 0.000 | 0.160 | 10 | 440 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.050 | 0.000 | 0.150 | 8 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.027 | 0.000 | 0.082 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.033 | 0.000 | 0.092 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.037 | 0.000 | 0.112 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.016 | 0.000 | 0.048 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.017 | 0.000 | 0.052 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.022 | 0.000 | 0.066 | 8 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.089 | 0.004 | 0.196 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.196 | 0.021 | 0.482 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.453 | 0.175 | 0.731 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.214 | 0.000 | 0.500 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.017 | 0.000 | 0.048 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.146 | 0.000 | 0.432 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.406 | 0.128 | 0.683 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.164 | 0.000 | 0.450 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.005 | 0.000 | 0.015 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.143 | 0.000 | 0.429 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.394 | 0.117 | 0.672 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.150 | 0.000 | 0.436 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.143 | 0.000 | 0.429 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.389 | 0.111 | 0.667 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.143 | 0.000 | 0.429 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.014 | 0.000 | 0.042 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.014 | 0.000 | 0.042 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.019 | 0.000 | 0.058 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.033 | 0.000 | 0.100 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.001 | 0.000 | 0.000 | 0.002 |
| es | 0.003 | 0.000 | 0.000 | 0.000 |
| hi | 0.043 | 0.027 | 0.055 | 0.069 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.003 | 0.096 | 0.608 | 0.231 |
| es | 0.175 | 0.000 | 0.471 | 0.279 |
| hi | 0.090 | 0.033 | 0.073 | 0.158 |
| zh | 0.087 | 0.006 | 0.139 | 0.000 |

## Language transfer: t0_native

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 |
| hi | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t0_cross_rendered

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.500 | 0.286 |
| es | 0.091 | 0.000 | 0.500 | 0.143 |
| hi | 0.000 | 0.000 | 0.000 | 0.286 |
| zh | 0.000 | 0.000 | 0.100 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.578 | 0.072 | 0.422 |
| model_swap | 0.683 | 0.367 | 0.000 | 0.494 |
| quantization | 0.322 | 0.000 | 0.008 | 0.094 |
| retriever | 0.958 | 0.111 | 0.008 |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.667 | 0.167 | 0.806 |
| model_swap | 0.992 | 0.500 | 0.017 | 0.906 |
| quantization | 0.667 | 0.256 | 0.000 | 0.467 |
| retriever | 0.967 | 0.544 | 0.000 |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.578 | 0.133 | 0.733 |
| model_swap | 0.675 | 0.433 | 0.008 | 0.817 |
| quantization | 0.433 | 0.589 | 0.033 | 0.800 |
| retriever | 0.658 | 0.539 | 0.000 |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.678 | 0.522 | 0.861 |
| model_swap | 1.000 | 0.708 | 0.125 | 0.678 |
| quantization | 0.644 | 0.050 | 0.000 | 0.022 |
| retriever | 0.825 | 0.644 | 0.108 |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.367 | 0.000 | 0.600 |
| model_swap | 0.500 | 0.000 | 0.000 | 0.328 |
| quantization | 0.000 | 0.000 | 0.000 | 0.000 |
| retriever | 0.500 | 0.506 | 0.000 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.500 | 0.972 |
| model_swap | 1.000 | 0.500 | 0.000 | 1.000 |
| quantization | 0.667 | 0.000 | 0.000 | 0.333 |
| retriever | 1.000 | 0.383 | 0.017 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.372 | 0.100 | 0.911 |
| model_swap | 0.642 | 0.092 | 0.033 | 0.878 |
| quantization | 0.556 | 0.333 | 0.000 | 0.833 |
| retriever | 0.592 | 0.311 | 0.000 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| quantization | 0.333 | 0.000 | 0.000 | 0.000 |
| retriever | 1.000 | 1.000 | 1.000 |  |
