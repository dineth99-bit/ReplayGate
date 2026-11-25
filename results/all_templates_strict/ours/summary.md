# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.002 | 0.001 | -0.010 | 0.019 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.041 | -0.053 | 0.026 | -0.003 | -0.024 | 0.026 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.012 | -0.020 | -0.036 | 0.007 | 0.159 | 0.036 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.161 | 0.187 | 0.095 | 0.091 | -0.015 | -0.052 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.065 | 0.070 | 0.100 | 0.061 | 0.084 | -0.306 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.088 | 0.089 | 0.084 | 0.161 | 0.114 | -0.190 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.021 | -0.022 | -0.019 | 0.028 | 0.060 | -0.289 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.054 | -0.063 | -0.024 | 0.001 | -0.043 | 0.008 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.003 | 0.001 | 0.006 | -0.002 | 0.013 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.001 | 0.006 | -0.011 | -0.019 | -0.004 | -0.046 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.008 | -0.027 | 0.015 | 0.019 | 0.205 | 0.164 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.178 | 0.155 | 0.241 | 0.135 | 0.492 | 0.351 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.084 | 0.086 | 0.022 | 0.136 | -0.007 | 0.287 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.065 | -0.070 | -0.100 | -0.061 | -0.084 | 0.306 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.023 | 0.019 | -0.016 | 0.100 | 0.030 | 0.116 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.005 | 0.007 | -0.004 | 0.007 | -0.016 | -0.013 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.008 | -0.001 | 0.011 | 0.148 | -0.006 | -0.036 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.157 | 0.120 | 0.247 | 0.258 | 0.502 | 0.282 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.037 | 0.041 | 0.024 | 0.014 | 0.014 | 0.035 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.088 | -0.089 | -0.084 | -0.161 | -0.114 | 0.190 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.023 | -0.019 | 0.016 | -0.100 | -0.030 | -0.116 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.049 | 0.046 | 0.033 | 0.037 | 0.168 | 0.041 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.021 | 0.022 | 0.019 | -0.028 | -0.060 | 0.289 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.001 | 0.000 | 0.000 | -0.003 | -0.028 | 0.025 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.040 | -0.052 | 0.030 | -0.005 | -0.015 | 0.010 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.006 | -0.018 | -0.035 | 0.010 | 0.247 | 0.037 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.174 | 0.200 | 0.125 | 0.090 | 0.005 | -0.060 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.069 | 0.072 | 0.100 | 0.087 | 0.105 | -0.325 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.086 | 0.098 | 0.005 | 0.147 | 0.072 | -0.220 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.005 | 0.010 | -0.018 | 0.028 | 0.077 | -0.300 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.043 | -0.050 | -0.028 | -0.005 | -0.007 | -0.007 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.005 | 0.005 | -0.013 | -0.007 | 0.003 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.007 | 0.013 | -0.007 | -0.037 | 0.007 | -0.045 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.007 | -0.025 | 0.013 | -0.005 | 0.220 | 0.158 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.190 | 0.172 | 0.240 | 0.110 | 0.460 | 0.370 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.093 | 0.095 | 0.025 | 0.147 | 0.000 | 0.285 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.069 | -0.072 | -0.100 | -0.087 | -0.105 | 0.325 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.017 | 0.025 | -0.095 | 0.060 | -0.033 | 0.105 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.009 | -0.013 | 0.015 | 0.000 | 0.000 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.014 | 0.005 | 0.037 | 0.128 | 0.033 | -0.080 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.150 | 0.115 | 0.247 | 0.182 | 0.547 | 0.250 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.045 | 0.048 | 0.048 | 0.015 | 0.062 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.086 | -0.098 | -0.005 | -0.147 | -0.072 | 0.220 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.017 | -0.025 | 0.095 | -0.060 | 0.033 | -0.105 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.020 | 0.007 | 0.028 | 0.030 | 0.228 | 0.030 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.005 | -0.010 | 0.018 | -0.028 | -0.077 | 0.300 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.335 | 0.314 | 0.355 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.006 | 0.004 | 0.011 | 2000 |
| t | G0_raw_stale | random | 0.285 | 0.266 | 0.306 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.035 | 0.027 | 0.043 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.035 | 0.028 | 0.044 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.992 | 0.986 | 0.995 | 2000 |
| t | G2_fresh_replay | amplified | 0.040 | 0.032 | 0.049 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.035 | 0.028 | 0.044 | 2000 |
| t | G2_fresh_replay | random | 0.031 | 0.024 | 0.040 | 2000 |
| t | G2_fresh_replay | replay | 0.036 | 0.029 | 0.046 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.030 | 0.024 | 0.039 | 2000 |
| t | G3L_per_language | - | 0.141 | 0.127 | 0.157 | 2000 |
| t | G3_representative | - | 0.035 | 0.028 | 0.045 | 2000 |
| t | G4_stratified | - | 0.013 | 0.009 | 0.020 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.006 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.026 | 0.020 | 0.034 | 2000 |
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
| t | G0_raw_stale | amplified | 0.809 | 0.626 | 0.957 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.502 | 0.253 | 0.762 | 10 | 1000 |
| t | G0_raw_stale | random | 0.944 | 0.888 | 0.992 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.598 | 0.352 | 0.853 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.343 | 0.100 | 0.631 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.731 | 0.526 | 0.912 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.621 | 0.380 | 0.870 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.653 | 0.412 | 0.888 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.740 | 0.529 | 0.919 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.322 | 0.100 | 0.561 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.959 | 0.926 | 0.990 | 10 | 1000 |
| t | G3L_per_language | - | 0.998 | 0.994 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.924 | 0.772 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.996 | 0.988 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.916 | 0.801 | 1.000 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.673 | 0.420 | 0.916 | 10 | 1000 |
| t0 | G0_raw_stale | cross_rendered | 0.475 | 0.219 | 0.768 | 10 | 1000 |
| t0 | G0_raw_stale | random | 0.905 | 0.808 | 0.991 | 10 | 1000 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G1_stale_mcnemar | amplified | 0.576 | 0.294 | 0.863 | 10 | 1000 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.381 | 0.105 | 0.674 | 10 | 1000 |
| t0 | G1_stale_mcnemar | random | 0.674 | 0.426 | 0.901 | 10 | 1000 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G2_fresh_replay | amplified | 0.576 | 0.294 | 0.863 | 10 | 1000 |
| t0 | G2_fresh_replay | cross_rendered | 0.381 | 0.105 | 0.674 | 10 | 1000 |
| t0 | G2_fresh_replay | random | 0.674 | 0.426 | 0.901 | 10 | 1000 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G3L_per_language | - | 0.999 | 0.997 | 1.000 | 10 | 1000 |
| t0 | G3_representative | - | 0.897 | 0.769 | 1.000 | 10 | 1000 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G4_stratified_anytime | - | 0.885 | 0.738 | 0.988 | 10 | 1000 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.157 | 0.047 | 0.292 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.292 | 0.119 | 0.476 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.061 | 0.016 | 0.121 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.236 | 0.087 | 0.418 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.365 | 0.167 | 0.583 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.151 | 0.038 | 0.288 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.216 | 0.069 | 0.391 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.205 | 0.064 | 0.372 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.144 | 0.034 | 0.284 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.377 | 0.175 | 0.593 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.164 | 0.041 | 0.324 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.311 | 0.117 | 0.513 | 18 | 1800 |
| population | t | G3_representative | - | 0.042 | 0.000 | 0.127 | 18 | 1800 |
| population | t | G4_stratified | - | 0.245 | 0.069 | 0.443 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.268 | 0.092 | 0.460 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.256 | 0.077 | 0.453 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.236 | 0.109 | 0.385 | 20 | 2000 |
| population | t0 | G0_raw_stale | cross_rendered | 0.263 | 0.098 | 0.457 | 20 | 2000 |
| population | t0 | G0_raw_stale | random | 0.090 | 0.039 | 0.146 | 20 | 2000 |
| population | t0 | G0_raw_stale | replay | 0.500 | 0.300 | 0.701 | 20 | 2000 |
| population | t0 | G0_raw_stale | replay_fixed | 0.500 | 0.299 | 0.700 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | amplified | 0.217 | 0.066 | 0.402 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.309 | 0.119 | 0.514 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | random | 0.164 | 0.040 | 0.320 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | replay | 0.500 | 0.300 | 0.701 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.495 | 0.289 | 0.695 | 20 | 2000 |
| population | t0 | G2_fresh_replay | amplified | 0.217 | 0.066 | 0.402 | 20 | 2000 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.309 | 0.119 | 0.514 | 20 | 2000 |
| population | t0 | G2_fresh_replay | random | 0.164 | 0.040 | 0.320 | 20 | 2000 |
| population | t0 | G2_fresh_replay | replay | 0.500 | 0.300 | 0.701 | 20 | 2000 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.495 | 0.289 | 0.695 | 20 | 2000 |
| population | t0 | G3L_per_language | - | 0.360 | 0.171 | 0.559 | 20 | 2000 |
| population | t0 | G3_representative | - | 0.054 | 0.004 | 0.121 | 20 | 2000 |
| population | t0 | G4_stratified | - | 0.439 | 0.239 | 0.639 | 20 | 2000 |
| population | t0 | G4_stratified_anytime | - | 0.327 | 0.148 | 0.514 | 20 | 2000 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.455 | 0.246 | 0.654 | 20 | 2000 |
| any_language | t | G0_raw_stale | amplified | 0.455 | 0.257 | 0.650 | 17 | 1700 |
| any_language | t | G0_raw_stale | cross_rendered | 0.688 | 0.494 | 0.866 | 17 | 1700 |
| any_language | t | G0_raw_stale | random | 0.405 | 0.200 | 0.609 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | amplified | 0.635 | 0.433 | 0.819 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.798 | 0.602 | 0.944 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | random | 0.568 | 0.360 | 0.762 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 17 | 1700 |
| any_language | t | G2_fresh_replay | amplified | 0.625 | 0.419 | 0.815 | 17 | 1700 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.592 | 0.394 | 0.785 | 17 | 1700 |
| any_language | t | G2_fresh_replay | random | 0.564 | 0.356 | 0.766 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay | 0.809 | 0.642 | 0.948 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.271 | 0.111 | 0.453 | 17 | 1700 |
| any_language | t | G3L_per_language | - | 0.038 | 0.001 | 0.097 | 17 | 1700 |
| any_language | t | G3_representative | - | 0.454 | 0.221 | 0.678 | 17 | 1700 |
| any_language | t | G4_stratified | - | 0.101 | 0.005 | 0.234 | 17 | 1700 |
| any_language | t | G4_stratified_anytime | - | 0.175 | 0.046 | 0.329 | 17 | 1700 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.084 | 0.001 | 0.199 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | amplified | 0.552 | 0.364 | 0.729 | 20 | 2000 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.713 | 0.513 | 0.892 | 20 | 2000 |
| any_language | t0 | G0_raw_stale | random | 0.438 | 0.254 | 0.617 | 20 | 2000 |
| any_language | t0 | G0_raw_stale | replay | 0.950 | 0.850 | 1.000 | 20 | 2000 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.050 | 0.000 | 0.150 | 20 | 2000 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.656 | 0.458 | 0.847 | 20 | 2000 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.760 | 0.566 | 0.918 | 20 | 2000 |
| any_language | t0 | G1_stale_mcnemar | random | 0.609 | 0.404 | 0.800 | 20 | 2000 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.950 | 0.850 | 1.000 | 20 | 2000 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.055 | 0.000 | 0.160 | 20 | 2000 |
| any_language | t0 | G2_fresh_replay | amplified | 0.656 | 0.458 | 0.847 | 20 | 2000 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.760 | 0.566 | 0.918 | 20 | 2000 |
| any_language | t0 | G2_fresh_replay | random | 0.609 | 0.404 | 0.800 | 20 | 2000 |
| any_language | t0 | G2_fresh_replay | replay | 0.950 | 0.850 | 1.000 | 20 | 2000 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.055 | 0.000 | 0.160 | 20 | 2000 |
| any_language | t0 | G3L_per_language | - | 0.070 | 0.003 | 0.158 | 20 | 2000 |
| any_language | t0 | G3_representative | - | 0.489 | 0.283 | 0.691 | 20 | 2000 |
| any_language | t0 | G4_stratified | - | 0.098 | 0.000 | 0.229 | 20 | 2000 |
| any_language | t0 | G4_stratified_anytime | - | 0.231 | 0.079 | 0.397 | 20 | 2000 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.089 | 0.000 | 0.221 | 20 | 2000 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.176 | 0.023 | 0.391 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.467 | 0.181 | 0.750 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.037 | 0.000 | 0.083 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.356 | 0.086 | 0.626 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.620 | 0.322 | 0.890 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.209 | 0.044 | 0.403 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.320 | 0.083 | 0.573 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.284 | 0.056 | 0.523 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.188 | 0.040 | 0.359 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.642 | 0.389 | 0.887 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.046 | 0.011 | 0.081 | 9 | 900 |
| en | t | G3L_per_language | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G4_stratified | - | 0.004 | 0.000 | 0.013 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.036 | 0.000 | 0.104 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.316 | 0.087 | 0.595 | 8 | 800 |
| en | t0 | G0_raw_stale | cross_rendered | 0.483 | 0.122 | 0.835 | 8 | 800 |
| en | t0 | G0_raw_stale | random | 0.050 | 0.000 | 0.143 | 8 | 800 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | amplified | 0.392 | 0.122 | 0.739 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.528 | 0.181 | 0.870 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | random | 0.195 | 0.013 | 0.430 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | amplified | 0.392 | 0.122 | 0.739 | 8 | 800 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.528 | 0.181 | 0.870 | 8 | 800 |
| en | t0 | G2_fresh_replay | random | 0.195 | 0.013 | 0.430 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G3L_per_language | - | 0.001 | 0.000 | 0.004 | 8 | 800 |
| en | t0 | G3_representative | - | 0.052 | 0.000 | 0.158 | 8 | 800 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G4_stratified_anytime | - | 0.116 | 0.000 | 0.296 | 8 | 800 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G0_raw_stale | amplified | 0.263 | 0.027 | 0.542 | 9 | 900 |
| es | t | G0_raw_stale | cross_rendered | 0.467 | 0.181 | 0.746 | 9 | 900 |
| es | t | G0_raw_stale | random | 0.136 | 0.000 | 0.358 | 9 | 900 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | amplified | 0.383 | 0.110 | 0.669 | 9 | 900 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.620 | 0.322 | 0.888 | 9 | 900 |
| es | t | G1_stale_mcnemar | random | 0.247 | 0.046 | 0.489 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G2_fresh_replay | amplified | 0.354 | 0.093 | 0.647 | 9 | 900 |
| es | t | G2_fresh_replay | cross_rendered | 0.300 | 0.054 | 0.571 | 9 | 900 |
| es | t | G2_fresh_replay | random | 0.223 | 0.040 | 0.453 | 9 | 900 |
| es | t | G2_fresh_replay | replay | 0.642 | 0.379 | 0.889 | 9 | 900 |
| es | t | G2_fresh_replay | replay_fixed | 0.150 | 0.024 | 0.358 | 9 | 900 |
| es | t | G3L_per_language | - | 0.054 | 0.000 | 0.159 | 9 | 900 |
| es | t | G3_representative | - | 0.111 | 0.000 | 0.333 | 9 | 900 |
| es | t | G4_stratified | - | 0.104 | 0.000 | 0.304 | 9 | 900 |
| es | t | G4_stratified_anytime | - | 0.143 | 0.000 | 0.359 | 9 | 900 |
| es | t | G4_stratified_fixed_alpha | - | 0.092 | 0.000 | 0.277 | 9 | 900 |
| es | t0 | G0_raw_stale | amplified | 0.369 | 0.098 | 0.662 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.529 | 0.233 | 0.809 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.251 | 0.041 | 0.503 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.427 | 0.134 | 0.711 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.619 | 0.322 | 0.897 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.430 | 0.164 | 0.699 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.427 | 0.134 | 0.711 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.619 | 0.322 | 0.897 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.430 | 0.164 | 0.699 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.062 | 0.000 | 0.184 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.261 | 0.036 | 0.522 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.021 | 0.000 | 0.063 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.199 | 0.036 | 0.413 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.007 | 0.000 | 0.021 | 10 | 1000 |
| zh | t | G0_raw_stale | amplified | 0.334 | 0.105 | 0.572 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.502 | 0.236 | 0.746 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.202 | 0.023 | 0.442 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.470 | 0.183 | 0.757 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.657 | 0.369 | 0.900 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.328 | 0.103 | 0.585 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.467 | 0.183 | 0.750 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.390 | 0.120 | 0.660 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.335 | 0.101 | 0.606 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.688 | 0.441 | 0.928 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.189 | 0.023 | 0.415 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.016 | 0.000 | 0.046 | 10 | 1000 |
| zh | t | G3_representative | - | 0.271 | 0.074 | 0.542 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.074 | 0.000 | 0.214 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.155 | 0.012 | 0.361 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.058 | 0.000 | 0.172 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.427 | 0.158 | 0.688 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.532 | 0.237 | 0.794 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.151 | 0.037 | 0.287 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.507 | 0.210 | 0.795 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.621 | 0.328 | 0.901 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.370 | 0.106 | 0.639 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.507 | 0.210 | 0.795 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.621 | 0.328 | 0.901 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.370 | 0.106 | 0.639 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.017 | 0.000 | 0.049 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.182 | 0.042 | 0.358 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.179 | 0.018 | 0.399 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.413 | 0.169 | 0.682 | 9 | 900 |
| hi | t | G0_raw_stale | cross_rendered | 0.631 | 0.386 | 0.864 | 9 | 900 |
| hi | t | G0_raw_stale | random | 0.308 | 0.074 | 0.588 | 9 | 900 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G1_stale_mcnemar | amplified | 0.608 | 0.310 | 0.860 | 9 | 900 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.771 | 0.444 | 0.994 | 9 | 900 |
| hi | t | G1_stale_mcnemar | random | 0.472 | 0.189 | 0.762 | 9 | 900 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G2_fresh_replay | amplified | 0.628 | 0.322 | 0.873 | 9 | 900 |
| hi | t | G2_fresh_replay | cross_rendered | 0.538 | 0.250 | 0.822 | 9 | 900 |
| hi | t | G2_fresh_replay | random | 0.483 | 0.183 | 0.780 | 9 | 900 |
| hi | t | G2_fresh_replay | replay | 0.753 | 0.502 | 0.934 | 9 | 900 |
| hi | t | G2_fresh_replay | replay_fixed | 0.132 | 0.018 | 0.329 | 9 | 900 |
| hi | t | G3L_per_language | - | 0.017 | 0.000 | 0.050 | 9 | 900 |
| hi | t | G3_representative | - | 0.418 | 0.111 | 0.751 | 9 | 900 |
| hi | t | G4_stratified | - | 0.078 | 0.000 | 0.233 | 9 | 900 |
| hi | t | G4_stratified_anytime | - | 0.160 | 0.001 | 0.374 | 9 | 900 |
| hi | t | G4_stratified_fixed_alpha | - | 0.063 | 0.000 | 0.190 | 9 | 900 |
| hi | t0 | G0_raw_stale | amplified | 0.544 | 0.290 | 0.778 | 11 | 1100 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.749 | 0.498 | 0.969 | 11 | 1100 |
| hi | t0 | G0_raw_stale | random | 0.336 | 0.134 | 0.548 | 11 | 1100 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.657 | 0.395 | 0.909 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.814 | 0.545 | 0.997 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | random | 0.567 | 0.317 | 0.815 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | amplified | 0.657 | 0.395 | 0.909 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.814 | 0.545 | 0.997 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | random | 0.567 | 0.317 | 0.815 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G3L_per_language | - | 0.015 | 0.000 | 0.045 | 11 | 1100 |
| hi | t0 | G3_representative | - | 0.400 | 0.146 | 0.658 | 11 | 1100 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G4_stratified_anytime | - | 0.167 | 0.026 | 0.348 | 11 | 1100 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G0_raw_stale | amplified | 0.393 | 0.165 | 0.624 | 12 | 1200 |
| sw | t | G0_raw_stale | cross_rendered | 0.672 | 0.426 | 0.884 | 12 | 1200 |
| sw | t | G0_raw_stale | random | 0.426 | 0.188 | 0.659 | 12 | 1200 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | amplified | 0.577 | 0.309 | 0.807 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.754 | 0.507 | 0.994 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | random | 0.618 | 0.366 | 0.838 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t | G2_fresh_replay | amplified | 0.575 | 0.309 | 0.814 | 12 | 1200 |
| sw | t | G2_fresh_replay | cross_rendered | 0.592 | 0.320 | 0.827 | 12 | 1200 |
| sw | t | G2_fresh_replay | random | 0.613 | 0.362 | 0.843 | 12 | 1200 |
| sw | t | G2_fresh_replay | replay | 0.804 | 0.596 | 0.978 | 12 | 1200 |
| sw | t | G2_fresh_replay | replay_fixed | 0.233 | 0.043 | 0.438 | 12 | 1200 |
| sw | t | G3L_per_language | - | 0.041 | 0.000 | 0.119 | 12 | 1200 |
| sw | t | G3_representative | - | 0.480 | 0.230 | 0.730 | 12 | 1200 |
| sw | t | G4_stratified | - | 0.082 | 0.000 | 0.232 | 12 | 1200 |
| sw | t | G4_stratified_anytime | - | 0.163 | 0.023 | 0.339 | 12 | 1200 |
| sw | t | G4_stratified_fixed_alpha | - | 0.070 | 0.000 | 0.208 | 12 | 1200 |
| sw | t0 | G0_raw_stale | amplified | 0.501 | 0.252 | 0.728 | 11 | 1100 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.673 | 0.400 | 0.909 | 11 | 1100 |
| sw | t0 | G0_raw_stale | random | 0.530 | 0.283 | 0.755 | 11 | 1100 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.637 | 0.361 | 0.897 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.740 | 0.483 | 0.989 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | random | 0.699 | 0.432 | 0.914 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.009 | 0.000 | 0.027 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | amplified | 0.637 | 0.361 | 0.897 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.740 | 0.483 | 0.989 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | random | 0.699 | 0.432 | 0.914 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.009 | 0.000 | 0.027 | 11 | 1100 |
| sw | t0 | G3L_per_language | - | 0.054 | 0.000 | 0.159 | 11 | 1100 |
| sw | t0 | G3_representative | - | 0.591 | 0.307 | 0.849 | 11 | 1100 |
| sw | t0 | G4_stratified | - | 0.080 | 0.000 | 0.240 | 11 | 1100 |
| sw | t0 | G4_stratified_anytime | - | 0.165 | 0.005 | 0.375 | 11 | 1100 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.070 | 0.000 | 0.210 | 11 | 1100 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.122 | 0.610 | 0.219 | 0.749 | False | 0.601 | 0.210 |
| t | qwen3-8b | qwen3-8b-q8 | 0.126 | 0.637 | 0.241 | 0.797 | False | 0.640 | 0.240 |
| t | qwen3-8b | qwen3-8b-q4 | 0.070 | 0.531 | 0.210 | 0.602 | False | 0.522 | 0.212 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.098 | 0.656 | 0.190 | 0.765 | False | 0.661 | 0.190 |
| t | qwen3-8b | qwen3-8b-k2 | 0.270 | 0.875 | 0.138 | 0.948 | False | 0.873 | 0.139 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.185 | 0.768 | 0.172 | 0.841 | False | 0.764 | 0.165 |
| t | qwen3-8b | llama31-8b-bf16 | 0.196 | 0.542 | 0.287 | 0.722 | False | 0.544 | 0.284 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.090 | 0.491 | 0.172 | 0.693 | False | 0.492 | 0.170 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.053 | 0.532 | 0.155 | 0.609 | False | 0.537 | 0.152 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.185 | 0.768 | 0.121 | 0.841 | False | 0.771 | 0.123 |
| t | gemma3-12b | gemma3-12b-q8 | 0.185 | 0.725 | 0.125 | 0.832 | False | 0.733 | 0.125 |
| t | gemma3-12b | gemma3-12b-q4 | 0.185 | 0.715 | 0.123 | 0.831 | False | 0.716 | 0.124 |
| t | gemma3-12b | gemma3-12b-qat | 0.173 | 0.738 | 0.149 | 0.801 | False | 0.738 | 0.144 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.352 | 0.842 | 0.327 | 0.930 | False | 0.841 | 0.325 |
| t | gemma3-12b | gemma3-12b-k2 | 0.272 | 0.884 | 0.093 | 0.941 | False | 0.886 | 0.093 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.122 | 0.610 | 0.106 | 0.749 | False | 0.612 | 0.101 |
| t | gemma3-12b | llama31-8b-bf16 | 0.196 | 0.542 | 0.234 | 0.722 | False | 0.546 | 0.233 |
| t | llama31-8b | llama31-8b-bf16 | 0.196 | 0.542 | 0.197 | 0.722 | False | 0.546 | 0.196 |
| t | llama31-8b | llama31-8b-q8 | 0.198 | 0.536 | 0.221 | 0.675 | False | 0.537 | 0.218 |
| t | llama31-8b | llama31-8b-q4 | 0.196 | 0.547 | 0.218 | 0.708 | False | 0.552 | 0.222 |
| t | llama31-8b | llama32-3b-bf16 | 0.366 | 0.725 | 0.529 | 0.829 | False | 0.723 | 0.521 |
| t | llama31-8b | llama31-8b-k2 | 0.235 | 0.713 | 0.171 | 0.856 | False | 0.714 | 0.168 |
| t | llama31-8b | qwen3-8b-bf16 | 0.122 | 0.610 | 0.087 | 0.749 | False | 0.612 | 0.085 |
| t | llama31-8b | gemma3-12b-bf16 | 0.185 | 0.768 | 0.093 | 0.841 | False | 0.770 | 0.094 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.090 | 0.491 | 0.181 | 0.693 | False | 0.495 | 0.177 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.135 | 0.575 | 0.261 | 0.731 | False | 0.574 | 0.268 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.122 | 0.610 | 0.189 | 0.749 | False | 0.608 | 0.192 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.101 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.100 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.060 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.095 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.275 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.186 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.106 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.058 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.173 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.176 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.162 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.359 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.262 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.101 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.186 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.186 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.178 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.201 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.336 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.232 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.101 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.106 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.126 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.101 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.207 | 0.180 | 0.236 | 799 | 0.039 | 0.034 | 0.044 | 4862 | 0.395 | 628.470 |
| t | G2_fresh_replay | replay_fixed | 0.194 | 0.168 | 0.223 | 799 | 0.037 | 0.032 | 0.042 | 4862 | 0.929 | 568.440 |
| t | G3L_per_language | - | 0.568 | 0.534 | 0.602 | 799 | 0.134 | 0.125 | 0.144 | 4862 | 0.996 | 4000.000 |
| t | G3_representative | - | 0.209 | 0.182 | 0.239 | 799 | 0.040 | 0.035 | 0.046 | 4862 | 0.887 | 4000.000 |
| t | G4_stratified | - | 0.008 | 0.003 | 0.016 | 799 | 0.001 | 0.001 | 0.003 | 4862 | 0.912 | 4277.538 |
| t | G4_stratified_anytime | - | 0.001 | 0.000 | 0.007 | 799 | 0.000 | 0.000 | 0.001 | 4862 | 0.825 | 3304.056 |
| t | G4_stratified_fixed_alpha | - | 0.171 | 0.147 | 0.199 | 799 | 0.030 | 0.025 | 0.035 | 4862 | 0.990 | 4231.281 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 0.072 | 492.404 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 0.982 | 362.705 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 0.998 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 0.885 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 0.993 | 4192.190 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 0.794 | 3281.858 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4896 | 1.000 | 4158.216 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.087 | 0.130 | 0.461 | 0.997 | 19 |
| t | replay | 100 | 100.000 | 0.059 | 0.117 | 0.416 | 0.997 | 19 |
| t | replay | 200 | 171.824 | 0.045 | 0.114 | 0.380 | 1.000 | 19 |
| t | replay | 400 | 195.836 | 0.042 | 0.115 | 0.375 | 0.997 | 19 |
| t | replay | 800 | 254.070 | 0.037 | 0.115 | 0.395 | 1.000 | 19 |
| t | replay | 1600 | 341.480 | 0.032 | 0.117 | 0.387 | 0.994 | 19 |
| t | replay_fixed | 50 | 50.000 | 0.079 | 0.134 | 0.214 | 1.000 | 19 |
| t | replay_fixed | 100 | 91.887 | 0.060 | 0.130 | 0.163 |  | 19 |
| t | replay_fixed | 200 | 148.461 | 0.053 | 0.127 | 0.167 |  | 19 |
| t | replay_fixed | 400 | 204.536 | 0.048 | 0.126 | 0.161 |  | 19 |
| t | replay_fixed | 800 | 272.675 | 0.043 | 0.132 | 0.196 |  | 19 |
| t | replay_fixed | 1600 | 381.203 | 0.036 | 0.136 | 0.240 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.057 | 0.423 | 0.500 | 1.000 | 19 |
| t0 | replay | 100 | 99.933 | 0.036 | 0.423 | 0.500 | 1.000 | 19 |
| t0 | replay | 200 | 146.379 | 0.026 | 0.422 | 0.500 | 1.000 | 19 |
| t0 | replay | 400 | 158.373 | 0.025 | 0.420 | 0.500 | 1.000 | 19 |
| t0 | replay | 800 | 209.695 | 0.020 | 0.415 | 0.500 | 1.000 | 19 |
| t0 | replay | 1600 | 275.679 | 0.015 | 0.407 | 0.500 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 50.000 | 0.060 | 0.334 | 0.423 |  | 19 |
| t0 | replay_fixed | 100 | 87.435 | 0.048 | 0.336 | 0.493 |  | 19 |
| t0 | replay_fixed | 200 | 144.120 | 0.043 | 0.336 | 0.495 |  | 19 |
| t0 | replay_fixed | 400 | 184.690 | 0.039 | 0.333 | 0.496 |  | 19 |
| t0 | replay_fixed | 800 | 251.400 | 0.034 | 0.327 | 0.500 |  | 19 |
| t0 | replay_fixed | 1600 | 338.342 | 0.030 | 0.324 | 0.500 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.709 | 0.441 | 0.969 | 9 | 540 | 0.249 |
| t | 0.500 | G2_fresh_replay | hi | 0.692 | 0.396 | 0.915 | 8 | 540 | 0.249 |
| t | 0.500 | G2_fresh_replay | sw | 0.740 | 0.495 | 0.973 | 10 | 720 | 0.249 |
| t | 0.500 | G2_fresh_replay | zh | 0.719 | 0.446 | 0.987 | 9 | 600 | 0.249 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.061 | 0.000 | 0.172 | 9 | 540 | 0.249 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.042 | 0.000 | 0.125 | 8 | 540 | 0.249 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.055 | 0.000 | 0.155 | 10 | 720 | 0.249 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.037 | 0.000 | 0.111 | 9 | 600 | 0.249 |
| t | 0.700 | G2_fresh_replay | es | 0.706 | 0.444 | 0.952 | 9 | 540 | 0.322 |
| t | 0.700 | G2_fresh_replay | hi | 0.698 | 0.406 | 0.917 | 8 | 540 | 0.322 |
| t | 0.700 | G2_fresh_replay | sw | 0.748 | 0.507 | 0.980 | 10 | 720 | 0.322 |
| t | 0.700 | G2_fresh_replay | zh | 0.717 | 0.457 | 0.970 | 9 | 600 | 0.322 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.094 | 0.000 | 0.272 | 9 | 540 | 0.322 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.052 | 0.000 | 0.156 | 8 | 540 | 0.322 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.086 | 0.000 | 0.246 | 10 | 720 | 0.322 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.048 | 0.000 | 0.141 | 9 | 600 | 0.322 |
| t | 0.900 | G2_fresh_replay | es | 0.635 | 0.374 | 0.885 | 9 | 540 | 0.542 |
| t | 0.900 | G2_fresh_replay | hi | 0.719 | 0.433 | 0.940 | 8 | 540 | 0.542 |
| t | 0.900 | G2_fresh_replay | sw | 0.753 | 0.524 | 0.955 | 10 | 720 | 0.542 |
| t | 0.900 | G2_fresh_replay | zh | 0.656 | 0.378 | 0.906 | 9 | 600 | 0.542 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.093 | 0.000 | 0.274 | 9 | 540 | 0.542 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.093 | 0.000 | 0.276 | 8 | 540 | 0.542 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.085 | 0.000 | 0.248 | 10 | 720 | 0.542 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.082 | 0.000 | 0.245 | 9 | 600 | 0.542 |
| t | 0.970 | G2_fresh_replay | es | 0.643 | 0.378 | 0.896 | 9 | 540 | 0.787 |
| t | 0.970 | G2_fresh_replay | hi | 0.760 | 0.475 | 0.960 | 8 | 540 | 0.787 |
| t | 0.970 | G2_fresh_replay | sw | 0.778 | 0.557 | 0.967 | 10 | 720 | 0.787 |
| t | 0.970 | G2_fresh_replay | zh | 0.676 | 0.387 | 0.930 | 9 | 600 | 0.787 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.102 | 0.000 | 0.298 | 9 | 540 | 0.787 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.081 | 0.000 | 0.223 | 8 | 540 | 0.787 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.109 | 0.002 | 0.288 | 10 | 720 | 0.787 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.078 | 0.000 | 0.204 | 9 | 600 | 0.787 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.216 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.216 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.216 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.216 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.216 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.216 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 660 | 0.216 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.216 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.271 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.271 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.271 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.271 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.271 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.271 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.002 | 0.000 | 0.006 | 9 | 660 | 0.271 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.271 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.468 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.468 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.468 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.468 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.007 | 0.000 | 0.022 | 9 | 600 | 0.468 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.468 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.087 | 0.000 | 0.261 | 9 | 660 | 0.468 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.468 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.726 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.726 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.726 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.726 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.102 | 0.000 | 0.306 | 9 | 600 | 0.726 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.015 | 0.000 | 0.045 | 10 | 660 | 0.726 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.100 | 0.000 | 0.300 | 9 | 660 | 0.726 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.017 | 0.000 | 0.050 | 9 | 600 | 0.726 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.031 | 0.000 | 0.075 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | es | 0.136 | 0.003 | 0.358 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | hi | 0.430 | 0.128 | 0.753 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | sw | 0.473 | 0.202 | 0.753 | 10 | 480 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | zh | 0.262 | 0.008 | 0.528 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | en | 0.006 | 0.000 | 0.017 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | hi | 0.420 | 0.125 | 0.750 | 8 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | sw | 0.441 | 0.168 | 0.741 | 10 | 480 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | zh | 0.254 | 0.000 | 0.517 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | hi | 0.403 | 0.125 | 0.750 | 8 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | sw | 0.412 | 0.145 | 0.700 | 10 | 480 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | zh | 0.244 | 0.000 | 0.511 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | hi | 0.388 | 0.125 | 0.750 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | sw | 0.387 | 0.120 | 0.687 | 10 | 480 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | zh | 0.233 | 0.000 | 0.478 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.025 | 0.000 | 0.069 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.133 | 0.003 | 0.350 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.153 | 0.009 | 0.397 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.182 | 0.037 | 0.384 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.200 | 0.000 | 0.433 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.019 | 0.000 | 0.053 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.125 | 0.003 | 0.336 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.119 | 0.003 | 0.344 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.127 | 0.010 | 0.320 | 10 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.136 | 0.000 | 0.336 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.036 | 0.000 | 0.103 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.142 | 0.003 | 0.353 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.106 | 0.000 | 0.312 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.133 | 0.000 | 0.330 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.108 | 0.003 | 0.292 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.119 | 0.000 | 0.350 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.118 | 0.000 | 0.320 | 10 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.144 | 0.000 | 0.350 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.008 | 0.000 | 0.025 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.106 | 0.000 | 0.300 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.084 | 0.000 | 0.253 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.096 | 0.000 | 0.272 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.078 | 0.000 | 0.228 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.014 | 0.000 | 0.042 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.094 | 0.000 | 0.256 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.059 | 0.000 | 0.178 | 8 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.085 | 0.000 | 0.230 | 10 | 480 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.053 | 0.000 | 0.158 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.083 | 0.000 | 0.250 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.087 | 0.000 | 0.262 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.076 | 0.000 | 0.226 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.081 | 0.000 | 0.236 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.069 | 0.000 | 0.208 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.028 | 0.000 | 0.084 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.062 | 0.000 | 0.188 | 10 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.053 | 0.000 | 0.158 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.009 | 0.000 | 0.028 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.048 | 0.000 | 0.142 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.008 | 0.000 | 0.025 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.075 | 0.000 | 0.225 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.034 | 0.000 | 0.103 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.068 | 0.000 | 0.203 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.036 | 0.000 | 0.108 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.033 | 0.000 | 0.098 | 10 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.008 | 0.000 | 0.025 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.007 | 0.000 | 0.022 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.046 | 0.000 | 0.139 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.281 | 0.075 | 0.522 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.443 | 0.190 | 0.695 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.546 | 0.256 | 0.834 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.253 | 0.039 | 0.467 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.036 | 0.000 | 0.107 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.256 | 0.056 | 0.494 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.415 | 0.165 | 0.680 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.517 | 0.222 | 0.833 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.211 | 0.028 | 0.411 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.012 | 0.000 | 0.037 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.194 | 0.028 | 0.444 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.348 | 0.100 | 0.620 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.461 | 0.150 | 0.778 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.118 | 0.000 | 0.279 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.002 | 0.000 | 0.005 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.175 | 0.008 | 0.397 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.307 | 0.065 | 0.600 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.447 | 0.117 | 0.778 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.065 | 0.000 | 0.176 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.028 | 0.000 | 0.083 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.100 | 0.000 | 0.300 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.097 | 0.000 | 0.292 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.108 | 0.000 | 0.325 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.014 | 0.000 | 0.042 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.094 | 0.000 | 0.283 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.103 | 0.000 | 0.308 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.086 | 0.000 | 0.258 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.097 | 0.000 | 0.292 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.022 | 0.000 | 0.067 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.075 | 0.000 | 0.225 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.014 | 0.000 | 0.042 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.069 | 0.000 | 0.208 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.008 | 0.000 | 0.025 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.078 | 0.000 | 0.233 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.017 | 0.000 | 0.050 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.044 | 0.000 | 0.133 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.025 | 0.000 | 0.075 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.380 | 0.357 | 0.219 | 0.169 | 0.322 |
| es | 0.193 | 0.189 | 0.124 | 0.090 | 0.182 |
| hi | 0.504 | 0.504 | 0.611 | 0.321 | 0.445 |
| sw | 0.187 | 0.156 | 0.130 | 0.182 | 0.123 |
| zh | 0.413 | 0.411 | 0.322 | 0.176 | 0.447 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.385 | 0.591 | 0.615 | 0.631 | 0.912 |
| es | 0.470 | 0.193 | 0.337 | 0.361 | 0.737 |
| hi | 0.765 | 0.611 | 0.613 | 0.646 | 0.878 |
| sw | 0.806 | 0.622 | 0.865 | 0.181 | 0.818 |
| zh | 0.387 | 0.287 | 0.315 | 0.301 | 0.453 |

## Language transfer: t0_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| hi | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t0_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.000 | 0.500 | 0.545 | 0.455 | 0.400 |
| es | 0.500 | 0.000 | 0.455 | 0.182 | 0.300 |
| hi | 0.750 | 0.600 | 0.000 | 0.727 | 0.700 |
| sw | 0.750 | 0.500 | 0.909 | 0.000 | 0.400 |
| zh | 0.375 | 0.200 | 0.182 | 0.091 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.622 | 0.967 | 0.778 |
| model_swap | 1.000 | 0.883 |  | 0.856 |
| prompt |  | 0.925 |  | 1.000 |
| quantization | 0.767 | 0.706 |  | 0.817 |
| retriever | 1.000 | 0.872 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.911 | 1.000 | 0.878 |
| model_swap | 1.000 | 0.950 |  | 0.983 |
| prompt |  | 0.875 |  | 1.000 |
| quantization | 0.917 | 0.661 |  | 0.844 |
| retriever | 1.000 | 0.933 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.650 | 0.733 | 0.811 |
| model_swap | 1.000 | 0.542 |  | 0.783 |
| prompt |  | 0.917 |  | 1.000 |
| quantization | 0.778 | 0.639 |  | 0.811 |
| retriever | 1.000 | 0.639 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.950 | 0.933 | 0.950 |
| model_swap | 1.000 | 0.867 |  | 0.967 |
| prompt |  | 0.708 |  | 1.000 |
| quantization | 0.717 | 0.361 |  | 0.594 |
| retriever | 1.000 | 1.000 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.611 | 0.483 | 0.894 |
| model_swap | 1.000 | 0.717 | 0.000 | 0.939 |
| prompt |  | 0.842 |  | 1.000 |
| quantization | 1.000 | 0.139 | 0.067 | 0.594 |
| retriever | 1.000 | 0.878 | 0.083 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.989 | 0.667 | 0.989 |
| model_swap | 1.000 | 1.000 | 0.150 | 1.000 |
| prompt |  | 0.967 |  | 1.000 |
| quantization | 1.000 | 0.728 | 0.167 | 0.778 |
| retriever | 1.000 | 1.000 | 0.600 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.656 | 0.225 | 0.833 |
| model_swap | 1.000 | 0.517 | 0.150 | 0.839 |
| prompt |  | 0.967 |  | 1.000 |
| quantization | 1.000 | 0.661 | 0.083 | 0.783 |
| retriever | 1.000 | 0.667 | 0.083 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.906 | 1.000 | 0.950 |
| retriever | 1.000 | 1.000 | 1.000 |  |
