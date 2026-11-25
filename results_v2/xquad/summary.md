# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.007 | 0.010 | -0.007 | 0.002 | -0.018 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.052 | -0.065 | -0.010 | 0.010 | 0.023 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.321 | 0.362 | 0.170 | 0.037 | 0.225 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.072 | 0.075 | 0.003 | 0.070 | 0.148 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.126 | 0.152 | 0.047 | -0.010 | -0.027 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.046 | 0.045 | 0.052 | -0.005 | 0.140 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.088 | -0.095 | -0.097 | -0.043 | -0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.019 | -0.022 | -0.017 | -0.008 | 0.008 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.038 | 0.047 | 0.023 | -0.015 | -0.022 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.070 | -0.073 | -0.097 | -0.037 | 0.010 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.028 | 0.025 | -0.022 | -0.002 | 0.237 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.061 | 0.067 | 0.018 | 0.043 | 0.065 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.126 | -0.152 | -0.047 | 0.010 | 0.027 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | -0.080 | -0.107 | 0.005 | 0.005 | 0.167 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.002 | 0.003 | -0.013 | 0.008 | -0.010 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.018 | 0.025 | -0.085 | 0.025 | 0.075 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | -0.016 | -0.047 | 0.117 | 0.133 | 0.107 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.081 | 0.092 | -0.015 | 0.107 | 0.017 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.046 | -0.045 | -0.052 | 0.005 | -0.140 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | 0.080 | 0.107 | -0.005 | -0.005 | -0.167 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.033 | 0.032 | 0.052 | 0.015 | 0.038 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.088 | 0.095 | 0.097 | 0.043 | 0.007 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.002 | 0.000 | -0.010 | 0.000 | -0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.057 | -0.070 | -0.040 | 0.010 | 0.060 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.292 | 0.330 | 0.170 | 0.010 | 0.190 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.072 | 0.070 | 0.030 | 0.070 | 0.190 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.115 | 0.140 | 0.030 | -0.020 | -0.010 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.055 | 0.060 | 0.030 | -0.020 | 0.120 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.106 | -0.120 | -0.070 | -0.050 | 0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.032 | -0.040 | 0.010 | 0.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.036 | 0.040 | 0.040 | 0.010 | -0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.073 | -0.080 | -0.080 | -0.030 | 0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.034 | 0.030 | -0.010 | 0.010 | 0.230 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.096 | 0.110 | 0.010 | 0.050 | 0.060 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.115 | -0.140 | -0.030 | 0.020 | 0.010 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | -0.060 | -0.080 | 0.000 | 0.000 | 0.130 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.001 | 0.000 | 0.020 | -0.010 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | -0.010 | -0.010 | -0.050 | 0.010 | 0.040 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | -0.079 | -0.120 | 0.100 | 0.090 | 0.140 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.074 | 0.080 | 0.010 | 0.110 | 0.020 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.055 | -0.060 | -0.030 | 0.020 | -0.120 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | 0.060 | 0.080 | 0.000 | 0.000 | -0.130 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.019 | 0.020 | 0.020 | 0.010 | 0.010 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.106 | 0.120 | 0.070 | 0.050 | -0.020 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.293 | 0.273 | 0.313 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.001 | 0.000 | 0.004 | 2000 |
| t | G0_raw_stale | random | 0.226 | 0.208 | 0.245 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.024 | 0.018 | 0.031 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.015 | 0.011 | 0.021 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.836 | 0.819 | 0.851 | 2000 |
| t | G2_fresh_replay | amplified | 0.022 | 0.017 | 0.030 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.028 | 0.022 | 0.036 | 2000 |
| t | G2_fresh_replay | random | 0.022 | 0.017 | 0.030 | 2000 |
| t | G2_fresh_replay | replay | 0.024 | 0.018 | 0.032 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.011 | 0.007 | 0.016 | 2000 |
| t | G3L_per_language | - | 0.100 | 0.087 | 0.113 | 2000 |
| t | G3_representative | - | 0.041 | 0.033 | 0.051 | 2000 |
| t | G4_stratified | - | 0.015 | 0.010 | 0.021 | 2000 |
| t | G4_stratified_anytime | - | 0.001 | 0.000 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.022 | 0.017 | 0.030 | 2000 |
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
| t | G0_raw_stale | amplified | 0.922 | 0.845 | 0.983 | 12 | 1200 |
| t | G0_raw_stale | cross_rendered | 0.225 | 0.056 | 0.418 | 12 | 1200 |
| t | G0_raw_stale | random | 0.844 | 0.730 | 0.938 | 12 | 1200 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G1_stale_mcnemar | amplified | 0.482 | 0.254 | 0.708 | 12 | 1200 |
| t | G1_stale_mcnemar | cross_rendered | 0.086 | 0.000 | 0.253 | 12 | 1200 |
| t | G1_stale_mcnemar | random | 0.425 | 0.230 | 0.620 | 12 | 1200 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G2_fresh_replay | amplified | 0.494 | 0.268 | 0.714 | 12 | 1200 |
| t | G2_fresh_replay | cross_rendered | 0.262 | 0.057 | 0.480 | 12 | 1200 |
| t | G2_fresh_replay | random | 0.504 | 0.283 | 0.715 | 12 | 1200 |
| t | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G2_fresh_replay | replay_fixed | 0.679 | 0.448 | 0.882 | 12 | 1200 |
| t | G3L_per_language | - | 0.945 | 0.847 | 0.999 | 12 | 1200 |
| t | G3_representative | - | 0.902 | 0.737 | 0.996 | 12 | 1200 |
| t | G4_stratified | - | 0.891 | 0.729 | 0.992 | 12 | 1200 |
| t | G4_stratified_anytime | - | 0.797 | 0.581 | 0.958 | 12 | 1200 |
| t | G4_stratified_fixed_alpha | - | 0.897 | 0.735 | 0.992 | 12 | 1200 |
| t0 | G0_raw_stale | amplified | 0.893 | 0.711 | 1.000 | 11 | 1100 |
| t0 | G0_raw_stale | cross_rendered | 0.350 | 0.091 | 0.635 | 11 | 1100 |
| t0 | G0_raw_stale | random | 0.915 | 0.822 | 0.992 | 11 | 1100 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | amplified | 0.313 | 0.077 | 0.577 | 11 | 1100 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.182 | 0.000 | 0.455 | 11 | 1100 |
| t0 | G1_stale_mcnemar | random | 0.507 | 0.295 | 0.729 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G2_fresh_replay | amplified | 0.313 | 0.077 | 0.577 | 11 | 1100 |
| t0 | G2_fresh_replay | cross_rendered | 0.182 | 0.000 | 0.455 | 11 | 1100 |
| t0 | G2_fresh_replay | random | 0.507 | 0.295 | 0.729 | 11 | 1100 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G3L_per_language | - | 0.957 | 0.877 | 1.000 | 11 | 1100 |
| t0 | G3_representative | - | 0.953 | 0.895 | 0.997 | 11 | 1100 |
| t0 | G4_stratified | - | 0.997 | 0.992 | 1.000 | 11 | 1100 |
| t0 | G4_stratified_anytime | - | 0.862 | 0.688 | 0.984 | 11 | 1100 |
| t0 | G4_stratified_fixed_alpha | - | 0.999 | 0.997 | 1.000 | 11 | 1100 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.139 | 0.036 | 0.260 | 20 | 2000 |
| population | t | G0_raw_stale | cross_rendered | 0.474 | 0.286 | 0.667 | 20 | 2000 |
| population | t | G0_raw_stale | random | 0.148 | 0.052 | 0.261 | 20 | 2000 |
| population | t | G0_raw_stale | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G0_raw_stale | replay_fixed | 0.400 | 0.200 | 0.600 | 20 | 2000 |
| population | t | G1_stale_mcnemar | amplified | 0.350 | 0.176 | 0.528 | 20 | 2000 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.548 | 0.348 | 0.748 | 20 | 2000 |
| population | t | G1_stale_mcnemar | random | 0.358 | 0.199 | 0.537 | 20 | 2000 |
| population | t | G1_stale_mcnemar | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.395 | 0.200 | 0.600 | 20 | 2000 |
| population | t | G2_fresh_replay | amplified | 0.322 | 0.164 | 0.495 | 20 | 2000 |
| population | t | G2_fresh_replay | cross_rendered | 0.462 | 0.269 | 0.668 | 20 | 2000 |
| population | t | G2_fresh_replay | random | 0.301 | 0.146 | 0.479 | 20 | 2000 |
| population | t | G2_fresh_replay | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G2_fresh_replay | replay_fixed | 0.388 | 0.214 | 0.564 | 20 | 2000 |
| population | t | G3L_per_language | - | 0.196 | 0.067 | 0.352 | 20 | 2000 |
| population | t | G3_representative | - | 0.059 | 0.001 | 0.164 | 20 | 2000 |
| population | t | G4_stratified | - | 0.205 | 0.067 | 0.364 | 20 | 2000 |
| population | t | G4_stratified_anytime | - | 0.215 | 0.067 | 0.384 | 20 | 2000 |
| population | t | G4_stratified_fixed_alpha | - | 0.214 | 0.075 | 0.373 | 20 | 2000 |
| population | t0 | G0_raw_stale | amplified | 0.120 | 0.017 | 0.255 | 21 | 2100 |
| population | t0 | G0_raw_stale | cross_rendered | 0.340 | 0.151 | 0.545 | 21 | 2100 |
| population | t0 | G0_raw_stale | random | 0.059 | 0.015 | 0.114 | 21 | 2100 |
| population | t0 | G0_raw_stale | replay | 0.524 | 0.333 | 0.715 | 21 | 2100 |
| population | t0 | G0_raw_stale | replay_fixed | 0.476 | 0.285 | 0.667 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | amplified | 0.360 | 0.182 | 0.582 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.429 | 0.238 | 0.667 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | random | 0.258 | 0.112 | 0.429 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | replay | 0.524 | 0.333 | 0.715 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.381 | 0.190 | 0.571 | 21 | 2100 |
| population | t0 | G2_fresh_replay | amplified | 0.360 | 0.182 | 0.582 | 21 | 2100 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.429 | 0.238 | 0.667 | 21 | 2100 |
| population | t0 | G2_fresh_replay | random | 0.258 | 0.112 | 0.429 | 21 | 2100 |
| population | t0 | G2_fresh_replay | replay | 0.524 | 0.333 | 0.715 | 21 | 2100 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.381 | 0.190 | 0.571 | 21 | 2100 |
| population | t0 | G3L_per_language | - | 0.227 | 0.098 | 0.373 | 21 | 2100 |
| population | t0 | G3_representative | - | 0.027 | 0.003 | 0.062 | 21 | 2100 |
| population | t0 | G4_stratified | - | 0.362 | 0.181 | 0.555 | 21 | 2100 |
| population | t0 | G4_stratified_anytime | - | 0.178 | 0.061 | 0.320 | 21 | 2100 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.378 | 0.189 | 0.569 | 21 | 2100 |
| any_language | t | G0_raw_stale | amplified | 0.185 | 0.055 | 0.351 | 17 | 1700 |
| any_language | t | G0_raw_stale | cross_rendered | 0.772 | 0.592 | 0.922 | 17 | 1700 |
| any_language | t | G0_raw_stale | random | 0.281 | 0.126 | 0.458 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | amplified | 0.555 | 0.345 | 0.746 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.881 | 0.704 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | random | 0.625 | 0.446 | 0.794 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t | G2_fresh_replay | amplified | 0.570 | 0.368 | 0.749 | 17 | 1700 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.734 | 0.541 | 0.902 | 17 | 1700 |
| any_language | t | G2_fresh_replay | random | 0.581 | 0.385 | 0.772 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.301 | 0.134 | 0.489 | 17 | 1700 |
| any_language | t | G3L_per_language | - | 0.112 | 0.015 | 0.251 | 17 | 1700 |
| any_language | t | G3_representative | - | 0.305 | 0.121 | 0.530 | 17 | 1700 |
| any_language | t | G4_stratified | - | 0.154 | 0.037 | 0.299 | 17 | 1700 |
| any_language | t | G4_stratified_anytime | - | 0.269 | 0.101 | 0.463 | 17 | 1700 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.136 | 0.031 | 0.269 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | amplified | 0.239 | 0.063 | 0.438 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.697 | 0.466 | 0.884 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | random | 0.289 | 0.116 | 0.473 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.062 | 0.000 | 0.188 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.722 | 0.512 | 0.906 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.812 | 0.625 | 1.000 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | random | 0.589 | 0.371 | 0.785 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | amplified | 0.722 | 0.512 | 0.906 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.812 | 0.625 | 1.000 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | random | 0.589 | 0.371 | 0.785 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 16 | 1600 |
| any_language | t0 | G3L_per_language | - | 0.069 | 0.009 | 0.148 | 16 | 1600 |
| any_language | t0 | G3_representative | - | 0.284 | 0.097 | 0.482 | 16 | 1600 |
| any_language | t0 | G4_stratified | - | 0.016 | 0.000 | 0.043 | 16 | 1600 |
| any_language | t0 | G4_stratified_anytime | - | 0.209 | 0.070 | 0.377 | 16 | 1600 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.002 | 0.000 | 0.005 | 16 | 1600 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.077 | 0.017 | 0.155 | 12 | 1200 |
| en | t | G0_raw_stale | cross_rendered | 0.775 | 0.582 | 0.944 | 12 | 1200 |
| en | t | G0_raw_stale | random | 0.156 | 0.062 | 0.270 | 12 | 1200 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| en | t | G1_stale_mcnemar | amplified | 0.517 | 0.293 | 0.746 | 12 | 1200 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.914 | 0.747 | 1.000 | 12 | 1200 |
| en | t | G1_stale_mcnemar | random | 0.575 | 0.380 | 0.770 | 12 | 1200 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| en | t | G2_fresh_replay | amplified | 0.506 | 0.286 | 0.732 | 12 | 1200 |
| en | t | G2_fresh_replay | cross_rendered | 0.738 | 0.520 | 0.943 | 12 | 1200 |
| en | t | G2_fresh_replay | random | 0.496 | 0.285 | 0.717 | 12 | 1200 |
| en | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| en | t | G2_fresh_replay | replay_fixed | 0.321 | 0.118 | 0.552 | 12 | 1200 |
| en | t | G3L_per_language | - | 0.055 | 0.001 | 0.153 | 12 | 1200 |
| en | t | G3_representative | - | 0.098 | 0.004 | 0.263 | 12 | 1200 |
| en | t | G4_stratified | - | 0.109 | 0.008 | 0.271 | 12 | 1200 |
| en | t | G4_stratified_anytime | - | 0.203 | 0.042 | 0.419 | 12 | 1200 |
| en | t | G4_stratified_fixed_alpha | - | 0.103 | 0.008 | 0.265 | 12 | 1200 |
| en | t0 | G0_raw_stale | amplified | 0.018 | 0.000 | 0.054 | 10 | 1000 |
| en | t0 | G0_raw_stale | cross_rendered | 0.615 | 0.317 | 0.899 | 10 | 1000 |
| en | t0 | G0_raw_stale | random | 0.057 | 0.002 | 0.133 | 10 | 1000 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| en | t0 | G1_stale_mcnemar | amplified | 0.656 | 0.375 | 0.892 | 10 | 1000 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.800 | 0.500 | 1.000 | 10 | 1000 |
| en | t0 | G1_stale_mcnemar | random | 0.443 | 0.212 | 0.668 | 10 | 1000 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| en | t0 | G2_fresh_replay | amplified | 0.656 | 0.375 | 0.892 | 10 | 1000 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.800 | 0.500 | 1.000 | 10 | 1000 |
| en | t0 | G2_fresh_replay | random | 0.443 | 0.212 | 0.668 | 10 | 1000 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| en | t0 | G3L_per_language | - | 0.003 | 0.000 | 0.009 | 10 | 1000 |
| en | t0 | G3_representative | - | 0.021 | 0.001 | 0.055 | 10 | 1000 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| en | t0 | G4_stratified_anytime | - | 0.063 | 0.000 | 0.132 | 10 | 1000 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G0_raw_stale | amplified | 0.049 | 0.006 | 0.117 | 7 | 700 |
| es | t | G0_raw_stale | cross_rendered | 0.800 | 0.514 | 1.000 | 7 | 700 |
| es | t | G0_raw_stale | random | 0.146 | 0.016 | 0.307 | 7 | 700 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G1_stale_mcnemar | amplified | 0.541 | 0.271 | 0.816 | 7 | 700 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.857 | 0.571 | 1.000 | 7 | 700 |
| es | t | G1_stale_mcnemar | random | 0.583 | 0.356 | 0.836 | 7 | 700 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G2_fresh_replay | amplified | 0.607 | 0.374 | 0.829 | 7 | 700 |
| es | t | G2_fresh_replay | cross_rendered | 0.734 | 0.449 | 1.000 | 7 | 700 |
| es | t | G2_fresh_replay | random | 0.504 | 0.233 | 0.796 | 7 | 700 |
| es | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t | G2_fresh_replay | replay_fixed | 0.186 | 0.000 | 0.420 | 7 | 700 |
| es | t | G3L_per_language | - | 0.010 | 0.000 | 0.030 | 7 | 700 |
| es | t | G3_representative | - | 0.166 | 0.000 | 0.451 | 7 | 700 |
| es | t | G4_stratified | - | 0.041 | 0.000 | 0.124 | 7 | 700 |
| es | t | G4_stratified_anytime | - | 0.164 | 0.023 | 0.389 | 7 | 700 |
| es | t | G4_stratified_fixed_alpha | - | 0.031 | 0.000 | 0.094 | 7 | 700 |
| es | t0 | G0_raw_stale | amplified | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G0_raw_stale | cross_rendered | 0.713 | 0.426 | 0.999 | 7 | 700 |
| es | t0 | G0_raw_stale | random | 0.126 | 0.001 | 0.330 | 7 | 700 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | amplified | 0.691 | 0.391 | 0.974 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | random | 0.457 | 0.179 | 0.771 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | amplified | 0.691 | 0.391 | 0.974 | 7 | 700 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.714 | 0.429 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | random | 0.457 | 0.179 | 0.771 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3L_per_language | - | 0.004 | 0.000 | 0.013 | 7 | 700 |
| es | t0 | G3_representative | - | 0.147 | 0.001 | 0.431 | 7 | 700 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G4_stratified_anytime | - | 0.064 | 0.000 | 0.156 | 7 | 700 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | amplified | 0.056 | 0.000 | 0.167 | 7 | 700 |
| zh | t | G0_raw_stale | cross_rendered | 0.660 | 0.374 | 0.944 | 7 | 700 |
| zh | t | G0_raw_stale | random | 0.063 | 0.004 | 0.161 | 7 | 700 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G1_stale_mcnemar | amplified | 0.271 | 0.077 | 0.520 | 7 | 700 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.853 | 0.567 | 1.000 | 7 | 700 |
| zh | t | G1_stale_mcnemar | random | 0.411 | 0.179 | 0.653 | 7 | 700 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G2_fresh_replay | amplified | 0.361 | 0.127 | 0.634 | 7 | 700 |
| zh | t | G2_fresh_replay | cross_rendered | 0.567 | 0.281 | 0.891 | 7 | 700 |
| zh | t | G2_fresh_replay | random | 0.413 | 0.151 | 0.704 | 7 | 700 |
| zh | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t | G2_fresh_replay | replay_fixed | 0.226 | 0.026 | 0.507 | 7 | 700 |
| zh | t | G3L_per_language | - | 0.083 | 0.000 | 0.249 | 7 | 700 |
| zh | t | G3_representative | - | 0.280 | 0.000 | 0.566 | 7 | 700 |
| zh | t | G4_stratified | - | 0.131 | 0.000 | 0.394 | 7 | 700 |
| zh | t | G4_stratified_anytime | - | 0.169 | 0.001 | 0.449 | 7 | 700 |
| zh | t | G4_stratified_fixed_alpha | - | 0.131 | 0.000 | 0.394 | 7 | 700 |
| zh | t0 | G0_raw_stale | amplified | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.630 | 0.230 | 1.000 | 5 | 500 |
| zh | t0 | G0_raw_stale | random | 0.144 | 0.000 | 0.432 | 5 | 500 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.716 | 0.356 | 0.964 | 5 | 500 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.800 | 0.400 | 1.000 | 5 | 500 |
| zh | t0 | G1_stale_mcnemar | random | 0.304 | 0.072 | 0.662 | 5 | 500 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G2_fresh_replay | amplified | 0.716 | 0.356 | 0.964 | 5 | 500 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.800 | 0.400 | 1.000 | 5 | 500 |
| zh | t0 | G2_fresh_replay | random | 0.304 | 0.072 | 0.662 | 5 | 500 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G3_representative | - | 0.200 | 0.000 | 0.600 | 5 | 500 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| hi | t | G0_raw_stale | amplified | 0.245 | 0.056 | 0.471 | 11 | 1100 |
| hi | t | G0_raw_stale | cross_rendered | 0.774 | 0.563 | 0.955 | 11 | 1100 |
| hi | t | G0_raw_stale | random | 0.347 | 0.132 | 0.575 | 11 | 1100 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | amplified | 0.591 | 0.359 | 0.809 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.906 | 0.725 | 1.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | random | 0.700 | 0.501 | 0.886 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t | G2_fresh_replay | amplified | 0.600 | 0.351 | 0.833 | 11 | 1100 |
| hi | t | G2_fresh_replay | cross_rendered | 0.741 | 0.512 | 0.955 | 11 | 1100 |
| hi | t | G2_fresh_replay | random | 0.643 | 0.406 | 0.875 | 11 | 1100 |
| hi | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G2_fresh_replay | replay_fixed | 0.258 | 0.055 | 0.497 | 11 | 1100 |
| hi | t | G3L_per_language | - | 0.164 | 0.019 | 0.362 | 11 | 1100 |
| hi | t | G3_representative | - | 0.466 | 0.196 | 0.738 | 11 | 1100 |
| hi | t | G4_stratified | - | 0.225 | 0.048 | 0.444 | 11 | 1100 |
| hi | t | G4_stratified_anytime | - | 0.357 | 0.109 | 0.624 | 11 | 1100 |
| hi | t | G4_stratified_fixed_alpha | - | 0.197 | 0.040 | 0.395 | 11 | 1100 |
| hi | t0 | G0_raw_stale | amplified | 0.294 | 0.000 | 0.589 | 9 | 900 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.668 | 0.336 | 0.890 | 9 | 900 |
| hi | t0 | G0_raw_stale | random | 0.414 | 0.117 | 0.712 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.639 | 0.336 | 0.891 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.778 | 0.444 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | random | 0.644 | 0.370 | 0.889 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | amplified | 0.639 | 0.336 | 0.891 | 9 | 900 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.778 | 0.444 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | random | 0.644 | 0.370 | 0.889 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G3L_per_language | - | 0.067 | 0.000 | 0.169 | 9 | 900 |
| hi | t0 | G3_representative | - | 0.464 | 0.150 | 0.778 | 9 | 900 |
| hi | t0 | G4_stratified | - | 0.023 | 0.000 | 0.070 | 9 | 900 |
| hi | t0 | G4_stratified_anytime | - | 0.216 | 0.027 | 0.457 | 9 | 900 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.002 | 0.000 | 0.007 | 9 | 900 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.075 | 0.917 | False | 0.829 | 0.078 |
| t | qwen3-8b | qwen3-8b-q8 | 0.388 | 0.859 | 0.077 | 0.938 | False | 0.858 | 0.072 |
| t | qwen3-8b | qwen3-8b-q4 | 0.341 | 0.868 | 0.080 | 0.917 | False | 0.873 | 0.080 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.694 | 0.898 | 0.246 | 0.989 | False | 0.899 | 0.250 |
| t | qwen3-8b | qwen3-8b-k2 | 0.434 | 0.889 | 0.055 | 0.961 | False | 0.892 | 0.053 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.495 | 0.866 | 0.095 | 0.961 | False | 0.864 | 0.094 |
| t | qwen3-8b | llama31-8b-bf16 | 0.447 | 0.731 | 0.216 | 0.846 | False | 0.732 | 0.212 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.299 | 0.807 | 0.081 | 0.916 | False | 0.801 | 0.082 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.495 | 0.866 | 0.121 | 0.961 | False | 0.866 | 0.124 |
| t | gemma3-12b | gemma3-12b-q8 | 0.479 | 0.893 | 0.096 | 0.953 | False | 0.894 | 0.093 |
| t | gemma3-12b | gemma3-12b-q4 | 0.542 | 0.871 | 0.111 | 0.971 | False | 0.872 | 0.108 |
| t | gemma3-12b | gemma3-12b-qat | 0.420 | 0.817 | 0.122 | 0.943 | False | 0.815 | 0.123 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.542 | 0.900 | 0.119 | 0.980 | False | 0.901 | 0.122 |
| t | gemma3-12b | gemma3-12b-k2 | 0.582 | 0.913 | 0.134 | 0.966 | False | 0.913 | 0.135 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.084 | 0.917 | False | 0.825 | 0.086 |
| t | gemma3-12b | llama31-8b-bf16 | 0.447 | 0.731 | 0.269 | 0.846 | False | 0.728 | 0.271 |
| t | llama31-8b | llama31-8b-bf16 | 0.447 | 0.731 | 0.229 | 0.846 | False | 0.729 | 0.229 |
| t | llama31-8b | llama31-8b-q8 | 0.416 | 0.702 | 0.197 | 0.900 | False | 0.702 | 0.195 |
| t | llama31-8b | llama31-8b-q4 | 0.447 | 0.689 | 0.249 | 0.888 | False | 0.686 | 0.251 |
| t | llama31-8b | llama32-3b-bf16 | 0.403 | 0.697 | 0.281 | 0.822 | False | 0.695 | 0.287 |
| t | llama31-8b | llama31-8b-k2 | 0.535 | 0.813 | 0.194 | 0.903 | False | 0.813 | 0.195 |
| t | llama31-8b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.057 | 0.917 | False | 0.825 | 0.058 |
| t | llama31-8b | gemma3-12b-bf16 | 0.495 | 0.866 | 0.090 | 0.961 | False | 0.867 | 0.089 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.299 | 0.807 | 0.144 | 0.916 | False | 0.808 | 0.144 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.321 | 0.729 | 0.108 | 0.859 | False | 0.729 | 0.106 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.368 | 0.825 | 0.105 | 0.917 | False | 0.824 | 0.108 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.392 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.336 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.685 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.465 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.509 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.449 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.288 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.509 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.477 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.544 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.436 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.542 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.605 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.449 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.449 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.450 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.439 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.370 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.522 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.509 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.288 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.307 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.393 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.156 | 0.133 | 0.183 | 800 | 0.027 | 0.023 | 0.032 | 4772 | 0.275 | 307.923 |
| t | G2_fresh_replay | replay_fixed | 0.102 | 0.083 | 0.125 | 800 | 0.018 | 0.015 | 0.023 | 4772 | 0.737 | 231.473 |
| t | G3L_per_language | - | 0.393 | 0.359 | 0.427 | 800 | 0.088 | 0.080 | 0.096 | 4772 | 0.977 | 4000.000 |
| t | G3_representative | - | 0.216 | 0.189 | 0.246 | 800 | 0.040 | 0.035 | 0.046 | 4772 | 0.936 | 4000.000 |
| t | G4_stratified | - | 0.009 | 0.004 | 0.018 | 800 | 0.001 | 0.001 | 0.003 | 4772 | 0.825 | 4108.397 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4772 | 0.751 | 3115.050 |
| t | G4_stratified_fixed_alpha | - | 0.135 | 0.113 | 0.160 | 800 | 0.024 | 0.020 | 0.029 | 4772 | 0.938 | 4091.140 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.132 | 265.582 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.924 | 156.612 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.943 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.933 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.826 | 4076.036 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.725 | 3040.445 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4825 | 0.999 | 4065.432 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.063 | 0.141 | 0.598 | 1.000 | 18 |
| t | replay | 100 | 99.928 | 0.038 | 0.139 | 0.599 | 1.000 | 18 |
| t | replay | 200 | 133.602 | 0.030 | 0.138 | 0.600 | 1.000 | 18 |
| t | replay | 400 | 133.672 | 0.030 | 0.139 | 0.600 | 1.000 | 18 |
| t | replay | 800 | 133.683 | 0.030 | 0.137 | 0.600 | 1.000 | 18 |
| t | replay | 1600 | 139.877 | 0.029 | 0.136 | 0.600 | 1.000 | 18 |
| t | replay_fixed | 50 | 50.000 | 0.068 | 0.190 | 0.402 | 1.000 | 18 |
| t | replay_fixed | 100 | 82.273 | 0.052 | 0.182 | 0.381 |  | 18 |
| t | replay_fixed | 200 | 82.924 | 0.052 | 0.184 | 0.378 |  | 18 |
| t | replay_fixed | 400 | 82.924 | 0.054 | 0.182 | 0.378 | 1.000 | 18 |
| t | replay_fixed | 800 | 82.798 | 0.052 | 0.183 | 0.358 |  | 18 |
| t | replay_fixed | 1600 | 88.314 | 0.049 | 0.182 | 0.379 |  | 18 |
| t0 | replay | 50 | 50.000 | 0.043 | 0.251 | 0.524 | 1.000 | 18 |
| t0 | replay | 100 | 99.077 | 0.019 | 0.252 | 0.524 | 1.000 | 18 |
| t0 | replay | 200 | 119.001 | 0.011 | 0.253 | 0.524 | 1.000 | 18 |
| t0 | replay | 400 | 119.007 | 0.011 | 0.252 | 0.524 | 1.000 | 18 |
| t0 | replay | 800 | 118.982 | 0.011 | 0.253 | 0.524 | 1.000 | 18 |
| t0 | replay | 1600 | 122.972 | 0.009 | 0.252 | 0.524 | 1.000 | 18 |
| t0 | replay_fixed | 50 | 49.692 | 0.044 | 0.330 | 0.373 |  | 18 |
| t0 | replay_fixed | 100 | 67.980 | 0.032 | 0.332 | 0.381 |  | 18 |
| t0 | replay_fixed | 200 | 67.915 | 0.033 | 0.332 | 0.381 |  | 18 |
| t0 | replay_fixed | 400 | 68.016 | 0.032 | 0.331 | 0.381 |  | 18 |
| t0 | replay_fixed | 800 | 67.940 | 0.032 | 0.332 | 0.381 |  | 18 |
| t0 | replay_fixed | 1600 | 70.744 | 0.030 | 0.331 | 0.381 |  | 18 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.360 |
| t | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.360 |
| t | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.360 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.031 | 0.000 | 0.088 | 7 | 420 | 0.360 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.190 | 0.038 | 0.383 | 10 | 660 | 0.360 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.126 | 0.000 | 0.379 | 7 | 420 | 0.360 |
| t | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.368 |
| t | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.368 |
| t | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.368 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.040 | 0.000 | 0.121 | 7 | 420 | 0.368 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.202 | 0.040 | 0.390 | 10 | 660 | 0.368 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.126 | 0.000 | 0.379 | 7 | 420 | 0.368 |
| t | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.452 |
| t | 0.900 | G2_fresh_replay | hi | 0.998 | 0.995 | 1.000 | 10 | 660 | 0.452 |
| t | 0.900 | G2_fresh_replay | zh | 0.995 | 0.990 | 1.000 | 7 | 420 | 0.452 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.019 | 0.000 | 0.057 | 7 | 420 | 0.452 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.222 | 0.040 | 0.438 | 10 | 660 | 0.452 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.129 | 0.000 | 0.386 | 7 | 420 | 0.452 |
| t | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.656 |
| t | 0.970 | G2_fresh_replay | hi | 0.998 | 0.995 | 1.000 | 10 | 660 | 0.656 |
| t | 0.970 | G2_fresh_replay | zh | 0.998 | 0.993 | 1.000 | 7 | 420 | 0.656 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.055 | 0.000 | 0.164 | 7 | 420 | 0.656 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.245 | 0.057 | 0.452 | 10 | 660 | 0.656 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.133 | 0.000 | 0.400 | 7 | 420 | 0.656 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.364 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.364 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 5 | 300 | 0.364 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.364 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.364 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 5 | 300 | 0.364 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.368 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.368 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 5 | 300 | 0.368 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.368 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.368 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 5 | 300 | 0.368 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.437 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.437 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 5 | 300 | 0.437 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.437 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.031 | 0.000 | 0.094 | 8 | 540 | 0.437 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 5 | 300 | 0.437 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.632 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.632 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 5 | 300 | 0.632 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.005 | 0.000 | 0.014 | 7 | 420 | 0.632 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.108 | 0.000 | 0.300 | 8 | 540 | 0.632 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 5 | 300 | 0.632 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.152 | 0.018 | 0.330 | 11 | 480 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | es | 0.225 | 0.014 | 0.511 | 7 | 280 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | hi | 0.500 | 0.243 | 0.753 | 10 | 440 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | zh | 0.275 | 0.000 | 0.561 | 7 | 280 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 2000 |  | en | 0.095 | 0.000 | 0.264 | 11 | 480 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 2000 |  | es | 0.161 | 0.000 | 0.446 | 7 | 280 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 2000 |  | hi | 0.455 | 0.175 | 0.735 | 10 | 440 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 2000 |  | zh | 0.275 | 0.000 | 0.561 | 7 | 280 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | en | 0.091 | 0.000 | 0.264 | 11 | 480 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 4000 |  | es | 0.150 | 0.000 | 0.436 | 7 | 280 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 4000 |  | hi | 0.450 | 0.160 | 0.740 | 10 | 440 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 4000 |  | zh | 0.279 | 0.000 | 0.564 | 7 | 280 | 0.069 | 0.039 | 0.119 | 160 |
| t | G3_representative | 8000 |  | en | 0.091 | 0.000 | 0.273 | 11 | 480 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | es | 0.143 | 0.000 | 0.429 | 7 | 280 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | hi | 0.450 | 0.150 | 0.750 | 10 | 440 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | zh | 0.286 | 0.000 | 0.571 | 7 | 280 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.178 | 0.017 | 0.381 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.118 | 0.000 | 0.318 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.331 | 0.072 | 0.593 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.136 | 0.000 | 0.407 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.201 | 0.026 | 0.405 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.139 | 0.000 | 0.354 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.318 | 0.080 | 0.565 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.143 | 0.000 | 0.421 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.220 | 0.043 | 0.430 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.146 | 0.000 | 0.361 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.325 | 0.080 | 0.583 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.143 | 0.004 | 0.414 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.134 | 0.000 | 0.311 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.071 | 0.000 | 0.214 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.285 | 0.050 | 0.525 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.136 | 0.000 | 0.407 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.130 | 0.005 | 0.296 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.071 | 0.000 | 0.200 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.250 | 0.057 | 0.455 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.129 | 0.000 | 0.386 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.128 | 0.013 | 0.291 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.064 | 0.000 | 0.179 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.220 | 0.045 | 0.405 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.118 | 0.000 | 0.354 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.091 | 0.000 | 0.259 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.011 | 0.000 | 0.032 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.215 | 0.022 | 0.435 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.132 | 0.000 | 0.396 | 7 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.084 | 0.000 | 0.239 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.011 | 0.000 | 0.032 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.158 | 0.020 | 0.340 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.121 | 0.000 | 0.364 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.077 | 0.000 | 0.227 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.004 | 0.000 | 0.011 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.160 | 0.003 | 0.383 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.118 | 0.000 | 0.354 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.077 | 0.000 | 0.232 | 11 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.168 | 0.000 | 0.355 | 10 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.121 | 0.000 | 0.364 | 7 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.064 | 0.000 | 0.191 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.122 | 0.000 | 0.290 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.100 | 0.000 | 0.300 | 7 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.032 | 0.000 | 0.095 | 11 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.107 | 0.000 | 0.253 | 10 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.050 | 0.000 | 0.150 | 7 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.083 | 0.011 | 0.192 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.175 | 0.014 | 0.457 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.505 | 0.195 | 0.809 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.200 | 0.000 | 0.600 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.017 | 0.000 | 0.044 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.146 | 0.000 | 0.432 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.453 | 0.156 | 0.766 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.200 | 0.000 | 0.600 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.143 | 0.000 | 0.429 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.444 | 0.138 | 0.756 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.200 | 0.000 | 0.600 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.143 | 0.000 | 0.429 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.438 | 0.125 | 0.750 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.200 | 0.000 | 0.600 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.028 | 0.000 | 0.084 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.016 | 0.000 | 0.047 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.028 | 0.000 | 0.084 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.034 | 0.000 | 0.103 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.016 | 0.000 | 0.047 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.025 | 0.000 | 0.075 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.037 | 0.000 | 0.112 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.016 | 0.000 | 0.047 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.016 | 0.000 | 0.047 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 5 | 200 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.002 | 0.000 | 0.000 |
| hi | 0.031 | 0.012 | 0.052 | 0.100 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.001 | 0.090 | 0.609 | 0.110 |
| es | 0.169 | 0.000 | 0.502 | 0.124 |
| hi | 0.081 | 0.002 | 0.059 | 0.110 |
| zh | 0.076 | 0.021 | 0.062 | 0.000 |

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
| en | 0.000 | 0.000 | 0.556 | 0.200 |
| es | 0.100 | 0.000 | 0.556 | 0.200 |
| hi | 0.000 | 0.000 | 0.000 | 0.400 |
| zh | 0.000 | 0.000 | 0.111 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.322 | 0.017 | 0.389 |
| model_swap | 0.900 | 0.100 | 0.083 | 0.311 |
| quantization | 0.189 | 0.000 | 0.000 | 0.033 |
| retriever | 1.000 | 0.033 | 0.008 |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.667 | 0.017 | 0.833 |
| model_swap | 1.000 | 0.500 | 0.175 | 0.833 |
| quantization | 0.683 | 0.150 | 0.017 | 0.461 |
| retriever | 0.950 | 0.372 | 0.058 |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.539 | 0.039 | 0.822 |
| model_swap | 0.592 | 0.433 | 0.008 | 0.722 |
| quantization | 0.600 | 0.550 | 0.008 | 0.817 |
| retriever | 0.600 | 0.489 | 0.050 |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.672 | 0.406 | 0.789 |
| model_swap | 1.000 | 0.733 | 0.183 | 0.578 |
| quantization | 0.717 | 0.028 | 0.033 | 0.044 |
| retriever | 0.800 | 0.622 | 0.300 |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.028 | 0.000 | 0.522 |
| model_swap | 0.500 | 0.000 | 0.000 | 0.267 |
| quantization | 0.000 | 0.000 | 0.000 | 0.000 |
| retriever | 0.600 | 0.300 | 0.000 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.944 | 0.958 | 0.994 |
| model_swap | 1.000 | 0.500 | 1.000 | 1.000 |
| quantization | 0.039 | 0.000 | 0.000 | 0.333 |
| retriever | 1.000 | 0.156 | 1.000 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.278 | 0.042 | 0.883 |
| model_swap | 0.575 | 0.092 | 0.067 | 0.844 |
| quantization | 0.706 | 0.256 | 0.033 | 0.878 |
| retriever | 0.583 | 0.244 | 0.083 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| quantization | 0.333 | 0.000 | 0.000 | 0.000 |
| retriever | 1.000 | 1.000 | 1.000 |  |
