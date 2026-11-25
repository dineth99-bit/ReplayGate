# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.006 | 0.010 | -0.010 | -0.004 | -0.019 | -0.001 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.006 | -0.007 | -0.023 | 0.021 | -0.012 | 0.007 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.011 | -0.016 | -0.039 | 0.019 | 0.077 | 0.023 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | -0.012 | 0.003 | -0.129 | 0.079 | -0.111 | -0.243 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.141 | 0.148 | 0.044 | 0.272 | 0.099 | -0.040 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.026 | -0.004 | -0.191 | 0.011 | -0.168 | -0.073 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.002 | -0.003 | 0.004 | 0.000 | 0.010 | 0.017 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.017 | 0.016 | 0.033 | 0.010 | 0.026 | 0.032 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.021 | 0.019 | 0.034 | 0.036 | 0.024 | 0.009 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.282 | 0.310 | 0.236 | 0.124 | 0.144 | 0.101 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | 0.012 | -0.003 | 0.129 | -0.079 | 0.111 | 0.243 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.153 | 0.144 | 0.173 | 0.193 | 0.210 | 0.203 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.012 | 0.014 | 0.012 | -0.012 | 0.007 | -0.016 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.026 | 0.032 | 0.010 | 0.003 | -0.012 | -0.006 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.144 | 0.154 | 0.160 | 0.064 | 0.086 | 0.034 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.141 | -0.148 | -0.044 | -0.272 | -0.099 | 0.040 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.153 | -0.144 | -0.173 | -0.193 | -0.210 | -0.203 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.017 | 0.021 | 0.000 | -0.002 | 0.009 | -0.024 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.026 | 0.004 | 0.191 | -0.011 | 0.168 | 0.073 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.011 | 0.013 | -0.013 | 0.013 | 0.007 | 0.027 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.026 | -0.033 | -0.047 | 0.040 | 0.027 | 0.027 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.008 | -0.013 | -0.067 | 0.040 | 0.107 | 0.047 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | -0.030 | -0.020 | -0.167 | 0.100 | -0.073 | -0.207 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.130 | 0.140 | -0.020 | 0.267 | 0.113 | -0.027 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.050 | -0.033 | -0.227 | 0.020 | -0.140 | -0.053 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.001 | 0.000 | -0.007 | -0.013 | 0.007 | -0.013 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.031 | 0.033 | 0.033 | 0.007 | 0.013 | 0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.029 | 0.027 | 0.060 | 0.040 | 0.013 | 0.013 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.290 | 0.320 | 0.240 | 0.127 | 0.133 | 0.093 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | 0.030 | 0.020 | 0.167 | -0.100 | 0.073 | 0.207 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.161 | 0.160 | 0.147 | 0.167 | 0.187 | 0.180 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.016 | -0.020 | 0.000 | -0.013 | 0.007 | 0.020 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.019 | 0.020 | 0.020 | 0.027 | -0.013 | 0.027 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.120 | 0.127 | 0.127 | 0.107 | 0.047 | 0.033 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.130 | -0.140 | 0.020 | -0.267 | -0.113 | 0.027 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.161 | -0.160 | -0.147 | -0.167 | -0.187 | -0.180 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.044 | 0.053 | 0.013 | 0.007 | 0.007 | -0.040 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.050 | 0.033 | 0.227 | -0.020 | 0.140 | 0.053 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.382 | 0.361 | 0.404 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.088 | 0.077 | 0.102 | 2000 |
| t | G0_raw_stale | random | 0.470 | 0.449 | 0.492 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 0.999 | 0.996 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.059 | 0.049 | 0.070 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.003 | 0.001 | 0.006 | 2000 |
| t | G1_stale_mcnemar | random | 0.102 | 0.089 | 0.116 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.943 | 0.931 | 0.952 | 2000 |
| t | G2_fresh_replay | amplified | 0.034 | 0.027 | 0.043 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.030 | 0.024 | 0.039 | 2000 |
| t | G2_fresh_replay | random | 0.030 | 0.023 | 0.038 | 2000 |
| t | G2_fresh_replay | replay | 0.021 | 0.015 | 0.028 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.016 | 0.011 | 0.022 | 2000 |
| t | G3L_per_language | - | 0.102 | 0.089 | 0.116 | 2000 |
| t | G3_representative | - | 0.038 | 0.031 | 0.048 | 2000 |
| t | G4_stratified | - | 0.013 | 0.009 | 0.019 | 2000 |
| t | G4_stratified_anytime | - | 0.002 | 0.001 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.027 | 0.021 | 0.035 | 2000 |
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
| t | G0_raw_stale | amplified | 0.958 | 0.915 | 0.991 | 11 | 1100 |
| t | G0_raw_stale | cross_rendered | 0.427 | 0.200 | 0.666 | 11 | 1100 |
| t | G0_raw_stale | random | 0.941 | 0.885 | 0.989 | 11 | 1100 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t | G1_stale_mcnemar | amplified | 0.690 | 0.500 | 0.868 | 11 | 1100 |
| t | G1_stale_mcnemar | cross_rendered | 0.158 | 0.032 | 0.318 | 11 | 1100 |
| t | G1_stale_mcnemar | random | 0.639 | 0.441 | 0.837 | 11 | 1100 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t | G2_fresh_replay | amplified | 0.553 | 0.314 | 0.783 | 11 | 1100 |
| t | G2_fresh_replay | cross_rendered | 0.167 | 0.054 | 0.315 | 11 | 1100 |
| t | G2_fresh_replay | random | 0.480 | 0.231 | 0.735 | 11 | 1100 |
| t | G2_fresh_replay | replay | 0.008 | 0.000 | 0.023 | 11 | 1100 |
| t | G2_fresh_replay | replay_fixed | 0.805 | 0.579 | 0.980 | 11 | 1100 |
| t | G3L_per_language | - | 0.926 | 0.869 | 0.976 | 11 | 1100 |
| t | G3_representative | - | 0.717 | 0.492 | 0.913 | 11 | 1100 |
| t | G4_stratified | - | 0.792 | 0.638 | 0.925 | 11 | 1100 |
| t | G4_stratified_anytime | - | 0.595 | 0.343 | 0.838 | 11 | 1100 |
| t | G4_stratified_fixed_alpha | - | 0.830 | 0.687 | 0.948 | 11 | 1100 |
| t0 | G0_raw_stale | amplified | 0.824 | 0.636 | 0.962 | 11 | 1100 |
| t0 | G0_raw_stale | cross_rendered | 0.391 | 0.204 | 0.593 | 11 | 1100 |
| t0 | G0_raw_stale | random | 0.919 | 0.817 | 0.993 | 11 | 1100 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | amplified | 0.480 | 0.238 | 0.712 | 11 | 1100 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.111 | 0.004 | 0.268 | 11 | 1100 |
| t0 | G1_stale_mcnemar | random | 0.585 | 0.354 | 0.805 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay_fixed | 0.982 | 0.945 | 1.000 | 11 | 1100 |
| t0 | G2_fresh_replay | amplified | 0.480 | 0.238 | 0.712 | 11 | 1100 |
| t0 | G2_fresh_replay | cross_rendered | 0.111 | 0.004 | 0.268 | 11 | 1100 |
| t0 | G2_fresh_replay | random | 0.585 | 0.354 | 0.805 | 11 | 1100 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G2_fresh_replay | replay_fixed | 0.982 | 0.945 | 1.000 | 11 | 1100 |
| t0 | G3L_per_language | - | 0.972 | 0.933 | 1.000 | 11 | 1100 |
| t0 | G3_representative | - | 0.953 | 0.896 | 1.000 | 11 | 1100 |
| t0 | G4_stratified | - | 0.970 | 0.910 | 1.000 | 11 | 1100 |
| t0 | G4_stratified_anytime | - | 0.795 | 0.610 | 0.953 | 11 | 1100 |
| t0 | G4_stratified_fixed_alpha | - | 0.984 | 0.951 | 1.000 | 11 | 1100 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.106 | 0.028 | 0.206 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.353 | 0.164 | 0.559 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.092 | 0.041 | 0.148 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.389 | 0.167 | 0.611 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.200 | 0.079 | 0.341 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.514 | 0.301 | 0.728 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.221 | 0.081 | 0.383 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.388 | 0.166 | 0.611 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.276 | 0.108 | 0.463 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.509 | 0.305 | 0.715 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.318 | 0.134 | 0.521 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.606 | 0.384 | 0.828 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.308 | 0.122 | 0.503 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.180 | 0.074 | 0.306 | 18 | 1800 |
| population | t | G3_representative | - | 0.177 | 0.046 | 0.337 | 18 | 1800 |
| population | t | G4_stratified | - | 0.278 | 0.128 | 0.441 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.264 | 0.103 | 0.453 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.267 | 0.116 | 0.432 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.147 | 0.038 | 0.268 | 19 | 1900 |
| population | t0 | G0_raw_stale | cross_rendered | 0.353 | 0.180 | 0.529 | 19 | 1900 |
| population | t0 | G0_raw_stale | random | 0.068 | 0.009 | 0.141 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay | 0.579 | 0.368 | 0.789 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay_fixed | 0.407 | 0.202 | 0.621 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | amplified | 0.303 | 0.129 | 0.483 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.515 | 0.303 | 0.722 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | random | 0.241 | 0.089 | 0.412 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay | 0.579 | 0.368 | 0.789 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.326 | 0.116 | 0.537 | 19 | 1900 |
| population | t0 | G2_fresh_replay | amplified | 0.303 | 0.129 | 0.483 | 19 | 1900 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.515 | 0.303 | 0.722 | 19 | 1900 |
| population | t0 | G2_fresh_replay | random | 0.241 | 0.089 | 0.412 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay | 0.579 | 0.368 | 0.789 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.326 | 0.116 | 0.537 | 19 | 1900 |
| population | t0 | G3L_per_language | - | 0.189 | 0.066 | 0.335 | 19 | 1900 |
| population | t0 | G3_representative | - | 0.027 | 0.000 | 0.065 | 19 | 1900 |
| population | t0 | G4_stratified | - | 0.336 | 0.129 | 0.543 | 19 | 1900 |
| population | t0 | G4_stratified_anytime | - | 0.146 | 0.048 | 0.271 | 19 | 1900 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.329 | 0.127 | 0.535 | 19 | 1900 |
| any_language | t | G0_raw_stale | amplified | 0.204 | 0.059 | 0.383 | 16 | 1600 |
| any_language | t | G0_raw_stale | cross_rendered | 0.642 | 0.421 | 0.834 | 16 | 1600 |
| any_language | t | G0_raw_stale | random | 0.242 | 0.085 | 0.413 | 16 | 1600 |
| any_language | t | G0_raw_stale | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t | G0_raw_stale | replay_fixed | 0.062 | 0.000 | 0.188 | 16 | 1600 |
| any_language | t | G1_stale_mcnemar | amplified | 0.454 | 0.253 | 0.651 | 16 | 1600 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.829 | 0.662 | 0.959 | 16 | 1600 |
| any_language | t | G1_stale_mcnemar | random | 0.498 | 0.286 | 0.696 | 16 | 1600 |
| any_language | t | G1_stale_mcnemar | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.062 | 0.000 | 0.188 | 16 | 1600 |
| any_language | t | G2_fresh_replay | amplified | 0.554 | 0.331 | 0.763 | 16 | 1600 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.823 | 0.662 | 0.944 | 16 | 1600 |
| any_language | t | G2_fresh_replay | random | 0.608 | 0.378 | 0.813 | 16 | 1600 |
| any_language | t | G2_fresh_replay | replay | 0.932 | 0.802 | 1.000 | 16 | 1600 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.237 | 0.072 | 0.429 | 16 | 1600 |
| any_language | t | G3L_per_language | - | 0.170 | 0.058 | 0.308 | 16 | 1600 |
| any_language | t | G3_representative | - | 0.439 | 0.220 | 0.659 | 16 | 1600 |
| any_language | t | G4_stratified | - | 0.267 | 0.107 | 0.443 | 16 | 1600 |
| any_language | t | G4_stratified_anytime | - | 0.509 | 0.286 | 0.720 | 16 | 1600 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.235 | 0.084 | 0.410 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | amplified | 0.318 | 0.134 | 0.505 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.669 | 0.474 | 0.835 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | random | 0.281 | 0.106 | 0.478 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.062 | 0.000 | 0.188 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.605 | 0.387 | 0.803 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.861 | 0.689 | 0.995 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | random | 0.534 | 0.326 | 0.738 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.075 | 0.000 | 0.212 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | amplified | 0.605 | 0.387 | 0.803 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.861 | 0.689 | 0.995 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | random | 0.534 | 0.326 | 0.738 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.075 | 0.000 | 0.212 | 16 | 1600 |
| any_language | t0 | G3L_per_language | - | 0.097 | 0.022 | 0.206 | 16 | 1600 |
| any_language | t0 | G3_representative | - | 0.283 | 0.091 | 0.485 | 16 | 1600 |
| any_language | t0 | G4_stratified | - | 0.084 | 0.000 | 0.229 | 16 | 1600 |
| any_language | t0 | G4_stratified_anytime | - | 0.358 | 0.176 | 0.547 | 16 | 1600 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.074 | 0.000 | 0.210 | 16 | 1600 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.048 | 0.000 | 0.125 | 6 | 600 |
| en | t | G0_raw_stale | cross_rendered | 0.443 | 0.118 | 0.752 | 6 | 600 |
| en | t | G0_raw_stale | random | 0.057 | 0.000 | 0.137 | 6 | 600 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t | G1_stale_mcnemar | amplified | 0.253 | 0.002 | 0.550 | 6 | 600 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.758 | 0.502 | 0.967 | 6 | 600 |
| en | t | G1_stale_mcnemar | random | 0.260 | 0.000 | 0.523 | 6 | 600 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t | G2_fresh_replay | amplified | 0.333 | 0.022 | 0.657 | 6 | 600 |
| en | t | G2_fresh_replay | cross_rendered | 0.730 | 0.513 | 0.900 | 6 | 600 |
| en | t | G2_fresh_replay | random | 0.310 | 0.000 | 0.633 | 6 | 600 |
| en | t | G2_fresh_replay | replay | 0.998 | 0.995 | 1.000 | 6 | 600 |
| en | t | G2_fresh_replay | replay_fixed | 0.187 | 0.000 | 0.480 | 6 | 600 |
| en | t | G3L_per_language | - | 0.040 | 0.000 | 0.083 | 6 | 600 |
| en | t | G3_representative | - | 0.062 | 0.000 | 0.135 | 6 | 600 |
| en | t | G4_stratified | - | 0.137 | 0.000 | 0.303 | 6 | 600 |
| en | t | G4_stratified_anytime | - | 0.272 | 0.000 | 0.552 | 6 | 600 |
| en | t | G4_stratified_fixed_alpha | - | 0.108 | 0.000 | 0.255 | 6 | 600 |
| en | t0 | G0_raw_stale | amplified | 0.159 | 0.001 | 0.381 | 8 | 800 |
| en | t0 | G0_raw_stale | cross_rendered | 0.496 | 0.262 | 0.703 | 8 | 800 |
| en | t0 | G0_raw_stale | random | 0.011 | 0.001 | 0.029 | 8 | 800 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | amplified | 0.391 | 0.139 | 0.663 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.848 | 0.636 | 0.992 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | random | 0.249 | 0.076 | 0.451 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | amplified | 0.391 | 0.139 | 0.663 | 8 | 800 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.848 | 0.636 | 0.992 | 8 | 800 |
| en | t0 | G2_fresh_replay | random | 0.249 | 0.076 | 0.451 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G3L_per_language | - | 0.001 | 0.000 | 0.004 | 8 | 800 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G4_stratified_anytime | - | 0.081 | 0.014 | 0.167 | 8 | 800 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G0_raw_stale | amplified | 0.011 | 0.001 | 0.029 | 8 | 800 |
| es | t | G0_raw_stale | cross_rendered | 0.434 | 0.175 | 0.709 | 8 | 800 |
| es | t | G0_raw_stale | random | 0.009 | 0.000 | 0.024 | 8 | 800 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | amplified | 0.154 | 0.029 | 0.311 | 8 | 800 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.782 | 0.588 | 0.944 | 8 | 800 |
| es | t | G1_stale_mcnemar | random | 0.210 | 0.041 | 0.420 | 8 | 800 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G2_fresh_replay | amplified | 0.270 | 0.074 | 0.513 | 8 | 800 |
| es | t | G2_fresh_replay | cross_rendered | 0.776 | 0.611 | 0.924 | 8 | 800 |
| es | t | G2_fresh_replay | random | 0.366 | 0.115 | 0.668 | 8 | 800 |
| es | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G2_fresh_replay | replay_fixed | 0.014 | 0.000 | 0.033 | 8 | 800 |
| es | t | G3L_per_language | - | 0.039 | 0.000 | 0.094 | 8 | 800 |
| es | t | G3_representative | - | 0.279 | 0.033 | 0.614 | 8 | 800 |
| es | t | G4_stratified | - | 0.103 | 0.000 | 0.240 | 8 | 800 |
| es | t | G4_stratified_anytime | - | 0.240 | 0.006 | 0.564 | 8 | 800 |
| es | t | G4_stratified_fixed_alpha | - | 0.071 | 0.000 | 0.176 | 8 | 800 |
| es | t0 | G0_raw_stale | amplified | 0.060 | 0.001 | 0.166 | 7 | 700 |
| es | t0 | G0_raw_stale | cross_rendered | 0.476 | 0.224 | 0.740 | 7 | 700 |
| es | t0 | G0_raw_stale | random | 0.014 | 0.001 | 0.034 | 7 | 700 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | amplified | 0.417 | 0.158 | 0.717 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.829 | 0.584 | 0.996 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | random | 0.280 | 0.087 | 0.521 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | amplified | 0.417 | 0.158 | 0.717 | 7 | 700 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.829 | 0.584 | 0.996 | 7 | 700 |
| es | t0 | G2_fresh_replay | random | 0.280 | 0.087 | 0.521 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3L_per_language | - | 0.001 | 0.000 | 0.004 | 7 | 700 |
| es | t0 | G3_representative | - | 0.013 | 0.000 | 0.039 | 7 | 700 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G4_stratified_anytime | - | 0.079 | 0.001 | 0.166 | 7 | 700 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | amplified | 0.234 | 0.010 | 0.531 | 7 | 700 |
| zh | t | G0_raw_stale | cross_rendered | 0.513 | 0.217 | 0.823 | 7 | 700 |
| zh | t | G0_raw_stale | random | 0.233 | 0.009 | 0.494 | 7 | 700 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G1_stale_mcnemar | amplified | 0.364 | 0.083 | 0.711 | 7 | 700 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.793 | 0.567 | 0.977 | 7 | 700 |
| zh | t | G1_stale_mcnemar | random | 0.384 | 0.099 | 0.724 | 7 | 700 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G2_fresh_replay | amplified | 0.430 | 0.141 | 0.809 | 7 | 700 |
| zh | t | G2_fresh_replay | cross_rendered | 0.769 | 0.580 | 0.937 | 7 | 700 |
| zh | t | G2_fresh_replay | random | 0.427 | 0.141 | 0.853 | 7 | 700 |
| zh | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| zh | t | G2_fresh_replay | replay_fixed | 0.099 | 0.000 | 0.279 | 7 | 700 |
| zh | t | G3L_per_language | - | 0.129 | 0.010 | 0.303 | 7 | 700 |
| zh | t | G3_representative | - | 0.417 | 0.131 | 0.823 | 7 | 700 |
| zh | t | G4_stratified | - | 0.217 | 0.010 | 0.492 | 7 | 700 |
| zh | t | G4_stratified_anytime | - | 0.401 | 0.120 | 0.781 | 7 | 700 |
| zh | t | G4_stratified_fixed_alpha | - | 0.187 | 0.003 | 0.439 | 7 | 700 |
| zh | t0 | G0_raw_stale | amplified | 0.249 | 0.041 | 0.502 | 9 | 900 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.610 | 0.343 | 0.840 | 9 | 900 |
| zh | t0 | G0_raw_stale | random | 0.318 | 0.070 | 0.604 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.500 | 0.220 | 0.770 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.864 | 0.673 | 0.994 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | random | 0.498 | 0.219 | 0.778 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | amplified | 0.500 | 0.220 | 0.770 | 9 | 900 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.864 | 0.673 | 0.994 | 9 | 900 |
| zh | t0 | G2_fresh_replay | random | 0.498 | 0.219 | 0.778 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G3L_per_language | - | 0.073 | 0.014 | 0.138 | 9 | 900 |
| zh | t0 | G3_representative | - | 0.366 | 0.111 | 0.667 | 9 | 900 |
| zh | t0 | G4_stratified | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| zh | t0 | G4_stratified_anytime | - | 0.404 | 0.147 | 0.662 | 9 | 900 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| hi | t | G0_raw_stale | amplified | 0.036 | 0.002 | 0.087 | 9 | 900 |
| hi | t | G0_raw_stale | cross_rendered | 0.497 | 0.229 | 0.757 | 9 | 900 |
| hi | t | G0_raw_stale | random | 0.080 | 0.001 | 0.224 | 9 | 900 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G1_stale_mcnemar | amplified | 0.236 | 0.068 | 0.451 | 9 | 900 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.807 | 0.623 | 0.961 | 9 | 900 |
| hi | t | G1_stale_mcnemar | random | 0.298 | 0.092 | 0.542 | 9 | 900 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G2_fresh_replay | amplified | 0.347 | 0.123 | 0.605 | 9 | 900 |
| hi | t | G2_fresh_replay | cross_rendered | 0.801 | 0.639 | 0.939 | 9 | 900 |
| hi | t | G2_fresh_replay | random | 0.437 | 0.160 | 0.723 | 9 | 900 |
| hi | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G2_fresh_replay | replay_fixed | 0.012 | 0.000 | 0.029 | 9 | 900 |
| hi | t | G3L_per_language | - | 0.068 | 0.010 | 0.146 | 9 | 900 |
| hi | t | G3_representative | - | 0.359 | 0.111 | 0.664 | 9 | 900 |
| hi | t | G4_stratified | - | 0.091 | 0.000 | 0.213 | 9 | 900 |
| hi | t | G4_stratified_anytime | - | 0.311 | 0.098 | 0.623 | 9 | 900 |
| hi | t | G4_stratified_fixed_alpha | - | 0.063 | 0.000 | 0.157 | 9 | 900 |
| hi | t0 | G0_raw_stale | amplified | 0.147 | 0.005 | 0.344 | 8 | 800 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.586 | 0.309 | 0.830 | 8 | 800 |
| hi | t0 | G0_raw_stale | random | 0.204 | 0.003 | 0.482 | 8 | 800 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.415 | 0.149 | 0.698 | 8 | 800 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.849 | 0.635 | 0.994 | 8 | 800 |
| hi | t0 | G1_stale_mcnemar | random | 0.339 | 0.079 | 0.633 | 8 | 800 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| hi | t0 | G2_fresh_replay | amplified | 0.415 | 0.149 | 0.698 | 8 | 800 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.849 | 0.635 | 0.994 | 8 | 800 |
| hi | t0 | G2_fresh_replay | random | 0.339 | 0.079 | 0.633 | 8 | 800 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| hi | t0 | G3L_per_language | - | 0.043 | 0.000 | 0.110 | 8 | 800 |
| hi | t0 | G3_representative | - | 0.261 | 0.011 | 0.536 | 8 | 800 |
| hi | t0 | G4_stratified | - | 0.001 | 0.000 | 0.004 | 8 | 800 |
| hi | t0 | G4_stratified_anytime | - | 0.220 | 0.001 | 0.483 | 8 | 800 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.001 | 0.000 | 0.004 | 8 | 800 |
| sw | t | G0_raw_stale | amplified | 0.156 | 0.003 | 0.406 | 8 | 800 |
| sw | t | G0_raw_stale | cross_rendered | 0.516 | 0.210 | 0.835 | 8 | 800 |
| sw | t | G0_raw_stale | random | 0.207 | 0.000 | 0.494 | 8 | 800 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| sw | t | G1_stale_mcnemar | amplified | 0.319 | 0.062 | 0.611 | 8 | 800 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.785 | 0.590 | 0.960 | 8 | 800 |
| sw | t | G1_stale_mcnemar | random | 0.374 | 0.104 | 0.685 | 8 | 800 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| sw | t | G2_fresh_replay | amplified | 0.404 | 0.143 | 0.700 | 8 | 800 |
| sw | t | G2_fresh_replay | cross_rendered | 0.796 | 0.620 | 0.948 | 8 | 800 |
| sw | t | G2_fresh_replay | random | 0.492 | 0.180 | 0.805 | 8 | 800 |
| sw | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| sw | t | G2_fresh_replay | replay_fixed | 0.130 | 0.000 | 0.378 | 8 | 800 |
| sw | t | G3L_per_language | - | 0.165 | 0.000 | 0.398 | 8 | 800 |
| sw | t | G3_representative | - | 0.404 | 0.124 | 0.746 | 8 | 800 |
| sw | t | G4_stratified | - | 0.160 | 0.000 | 0.410 | 8 | 800 |
| sw | t | G4_stratified_anytime | - | 0.351 | 0.025 | 0.681 | 8 | 800 |
| sw | t | G4_stratified_fixed_alpha | - | 0.144 | 0.000 | 0.394 | 8 | 800 |
| sw | t0 | G0_raw_stale | amplified | 0.281 | 0.081 | 0.517 | 10 | 1000 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.678 | 0.429 | 0.888 | 10 | 1000 |
| sw | t0 | G0_raw_stale | random | 0.341 | 0.114 | 0.603 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.600 | 0.337 | 0.846 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.881 | 0.706 | 1.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | random | 0.565 | 0.279 | 0.825 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.020 | 0.000 | 0.060 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | amplified | 0.600 | 0.337 | 0.846 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.881 | 0.706 | 1.000 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | random | 0.565 | 0.279 | 0.825 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.020 | 0.000 | 0.060 | 10 | 1000 |
| sw | t0 | G3L_per_language | - | 0.144 | 0.028 | 0.329 | 10 | 1000 |
| sw | t0 | G3_representative | - | 0.352 | 0.109 | 0.638 | 10 | 1000 |
| sw | t0 | G4_stratified | - | 0.034 | 0.000 | 0.100 | 10 | 1000 |
| sw | t0 | G4_stratified_anytime | - | 0.434 | 0.170 | 0.705 | 10 | 1000 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.019 | 0.000 | 0.055 | 10 | 1000 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.234 | 0.905 | 0.106 | 0.949 | False | 0.903 | 0.109 |
| t | qwen3-8b | qwen3-8b-q8 | 0.226 | 0.881 | 0.147 | 0.940 | False | 0.879 | 0.155 |
| t | qwen3-8b | qwen3-8b-q4 | 0.219 | 0.863 | 0.152 | 0.931 | False | 0.862 | 0.156 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.217 | 0.892 | 0.119 | 0.917 | False | 0.890 | 0.117 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.235 | 0.940 | 0.079 | 0.951 | False | 0.942 | 0.081 |
| t | qwen3-8b | llama31-8b-bf16 | 0.367 | 0.786 | 0.329 | 0.906 | False | 0.786 | 0.331 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.194 | 0.853 | 0.110 | 0.910 | False | 0.854 | 0.110 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.235 | 0.940 | 0.076 | 0.951 | False | 0.941 | 0.074 |
| t | gemma3-12b | gemma3-12b-q8 | 0.208 | 0.920 | 0.038 | 0.946 | False | 0.918 | 0.038 |
| t | gemma3-12b | gemma3-12b-q4 | 0.251 | 0.913 | 0.080 | 0.934 | False | 0.913 | 0.079 |
| t | gemma3-12b | gemma3-12b-qat | 0.225 | 0.887 | 0.054 | 0.898 | False | 0.886 | 0.051 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.489 | 0.973 | 0.054 | 0.991 | False | 0.972 | 0.054 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.234 | 0.905 | 0.074 | 0.949 | False | 0.907 | 0.074 |
| t | gemma3-12b | llama31-8b-bf16 | 0.367 | 0.786 | 0.276 | 0.906 | False | 0.785 | 0.275 |
| t | llama31-8b | llama31-8b-bf16 | 0.367 | 0.786 | 0.288 | 0.906 | False | 0.783 | 0.289 |
| t | llama31-8b | llama31-8b-q8 | 0.382 | 0.796 | 0.301 | 0.893 | False | 0.796 | 0.300 |
| t | llama31-8b | llama31-8b-q4 | 0.392 | 0.787 | 0.253 | 0.885 | False | 0.787 | 0.257 |
| t | llama31-8b | llama32-3b-bf16 | 0.509 | 0.782 | 0.478 | 0.897 | False | 0.781 | 0.465 |
| t | llama31-8b | qwen3-8b-bf16 | 0.234 | 0.905 | 0.074 | 0.949 | False | 0.905 | 0.074 |
| t | llama31-8b | gemma3-12b-bf16 | 0.235 | 0.940 | 0.064 | 0.951 | False | 0.940 | 0.065 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.194 | 0.853 | 0.099 | 0.910 | False | 0.853 | 0.098 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.216 | 0.800 | 0.092 | 0.878 | False | 0.801 | 0.092 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.234 | 0.905 | 0.134 | 0.949 | False | 0.905 | 0.138 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.230 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.241 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.203 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.221 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.199 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.360 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.199 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.198 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.230 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.229 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.489 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.230 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.360 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.360 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.344 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.379 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.481 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.230 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.199 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.223 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.230 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.149 | 0.126 | 0.175 | 800 | 0.026 | 0.022 | 0.031 | 4730 | 0.274 | 564.496 |
| t | G2_fresh_replay | replay_fixed | 0.117 | 0.097 | 0.142 | 800 | 0.020 | 0.017 | 0.025 | 4730 | 0.798 | 350.400 |
| t | G3L_per_language | - | 0.409 | 0.375 | 0.443 | 800 | 0.088 | 0.080 | 0.096 | 4730 | 0.958 | 4000.000 |
| t | G3_representative | - | 0.226 | 0.199 | 0.257 | 800 | 0.043 | 0.038 | 0.049 | 4730 | 0.832 | 4000.000 |
| t | G4_stratified | - | 0.003 | 0.001 | 0.009 | 800 | 0.000 | 0.000 | 0.002 | 4730 | 0.767 | 4178.232 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4730 | 0.647 | 3352.104 |
| t | G4_stratified_fixed_alpha | - | 0.106 | 0.087 | 0.130 | 800 | 0.020 | 0.016 | 0.024 | 4730 | 0.913 | 4144.995 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.255 | 522.531 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.940 | 277.179 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.993 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.969 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.962 | 4125.917 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.780 | 3155.547 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4880 | 0.992 | 4107.468 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.064 | 0.212 | 0.606 | 0.995 | 15 |
| t | replay | 100 | 100.000 | 0.044 | 0.208 | 0.606 | 0.998 | 15 |
| t | replay | 200 | 180.654 | 0.028 | 0.207 | 0.605 | 0.995 | 15 |
| t | replay | 400 | 201.996 | 0.026 | 0.208 | 0.605 | 0.998 | 15 |
| t | replay | 800 | 219.493 | 0.024 | 0.204 | 0.606 | 0.995 | 15 |
| t | replay | 1600 | 265.450 | 0.020 | 0.196 | 0.608 | 0.998 | 15 |
| t | replay_fixed | 50 | 50.000 | 0.078 | 0.238 | 0.397 | 0.942 | 15 |
| t | replay_fixed | 100 | 94.304 | 0.059 | 0.231 | 0.343 | 0.968 | 15 |
| t | replay_fixed | 200 | 125.451 | 0.057 | 0.232 | 0.310 | 0.889 | 15 |
| t | replay_fixed | 400 | 125.422 | 0.057 | 0.231 | 0.307 | 0.875 | 15 |
| t | replay_fixed | 800 | 134.986 | 0.053 | 0.233 | 0.302 | 1.000 | 15 |
| t | replay_fixed | 1600 | 155.745 | 0.051 | 0.232 | 0.294 | 0.867 | 15 |
| t0 | replay | 50 | 50.000 | 0.047 | 0.301 | 0.579 | 1.000 | 15 |
| t0 | replay | 100 | 100.000 | 0.031 | 0.300 | 0.579 | 1.000 | 15 |
| t0 | replay | 200 | 177.621 | 0.019 | 0.299 | 0.579 | 1.000 | 15 |
| t0 | replay | 400 | 190.912 | 0.018 | 0.300 | 0.579 | 1.000 | 15 |
| t0 | replay | 800 | 208.742 | 0.017 | 0.297 | 0.579 | 1.000 | 15 |
| t0 | replay | 1600 | 247.407 | 0.013 | 0.291 | 0.579 | 1.000 | 15 |
| t0 | replay_fixed | 50 | 50.000 | 0.052 | 0.367 | 0.368 |  | 15 |
| t0 | replay_fixed | 100 | 91.437 | 0.040 | 0.367 | 0.333 |  | 15 |
| t0 | replay_fixed | 200 | 111.954 | 0.036 | 0.368 | 0.329 |  | 15 |
| t0 | replay_fixed | 400 | 111.838 | 0.037 | 0.367 | 0.326 |  | 15 |
| t0 | replay_fixed | 800 | 121.487 | 0.035 | 0.369 | 0.325 |  | 15 |
| t0 | replay_fixed | 1600 | 137.625 | 0.031 | 0.374 | 0.316 |  | 15 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.124 |
| t | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.124 |
| t | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.124 |
| t | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.124 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.025 | 0.000 | 0.075 | 6 | 480 | 0.124 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.021 | 0.000 | 0.064 | 7 | 540 | 0.124 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.056 | 0.000 | 0.167 | 6 | 480 | 0.124 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.158 | 0.000 | 0.425 | 6 | 420 | 0.124 |
| t | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.139 |
| t | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.139 |
| t | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.139 |
| t | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.139 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.047 | 0.000 | 0.125 | 6 | 480 | 0.139 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.040 | 0.000 | 0.107 | 7 | 540 | 0.139 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.064 | 0.000 | 0.175 | 6 | 480 | 0.139 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.192 | 0.008 | 0.472 | 6 | 420 | 0.139 |
| t | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.228 |
| t | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.228 |
| t | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.228 |
| t | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.228 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.142 | 0.000 | 0.319 | 6 | 480 | 0.228 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.121 | 0.000 | 0.274 | 7 | 540 | 0.228 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.107 | 0.000 | 0.219 | 6 | 480 | 0.228 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.261 | 0.022 | 0.561 | 6 | 420 | 0.228 |
| t | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.444 |
| t | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.444 |
| t | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.444 |
| t | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.444 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.203 | 0.000 | 0.458 | 6 | 480 | 0.444 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.174 | 0.000 | 0.393 | 7 | 540 | 0.444 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.129 | 0.000 | 0.290 | 6 | 480 | 0.444 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.333 | 0.056 | 0.633 | 6 | 420 | 0.444 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.119 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.119 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.119 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.119 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.119 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 6 | 480 | 0.119 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.119 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.119 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.131 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.131 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.131 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.131 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.131 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 6 | 480 | 0.131 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.131 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.131 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.211 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.211 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.211 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.211 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.211 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.011 | 0.000 | 0.033 | 6 | 480 | 0.211 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.040 | 0.000 | 0.102 | 8 | 600 | 0.211 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.008 | 0.000 | 0.025 | 8 | 540 | 0.211 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.420 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.420 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.420 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.420 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.420 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.111 | 0.000 | 0.333 | 6 | 480 | 0.420 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.117 | 0.000 | 0.283 | 8 | 600 | 0.420 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.094 | 0.000 | 0.260 | 8 | 540 | 0.420 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.160 | 0.000 | 0.320 | 5 | 240 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | es | 0.358 | 0.096 | 0.692 | 6 | 320 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | hi | 0.450 | 0.143 | 0.757 | 7 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | sw | 0.382 | 0.096 | 0.715 | 6 | 320 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | zh | 0.496 | 0.163 | 0.833 | 6 | 280 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 2000 |  | en | 0.055 | 0.000 | 0.135 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G3_representative | 2000 |  | es | 0.292 | 0.046 | 0.617 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G3_representative | 2000 |  | hi | 0.393 | 0.079 | 0.711 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G3_representative | 2000 |  | sw | 0.324 | 0.046 | 0.657 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G3_representative | 2000 |  | zh | 0.487 | 0.158 | 0.821 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G3_representative | 4000 |  | en | 0.005 | 0.000 | 0.015 | 5 | 240 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | es | 0.254 | 0.004 | 0.588 | 6 | 320 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | hi | 0.361 | 0.011 | 0.714 | 7 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | sw | 0.282 | 0.004 | 0.615 | 6 | 320 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | zh | 0.483 | 0.150 | 0.833 | 6 | 280 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | es | 0.248 | 0.000 | 0.581 | 6 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | hi | 0.355 | 0.000 | 0.711 | 7 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | sw | 0.276 | 0.000 | 0.610 | 6 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | zh | 0.487 | 0.154 | 0.833 | 6 | 280 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.240 | 0.000 | 0.540 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.196 | 0.000 | 0.429 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.168 | 0.000 | 0.371 | 7 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.135 | 0.000 | 0.301 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.300 | 0.017 | 0.633 | 6 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.280 | 0.000 | 0.620 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.171 | 0.000 | 0.346 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.146 | 0.000 | 0.300 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.139 | 0.000 | 0.306 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.250 | 0.008 | 0.558 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.295 | 0.000 | 0.655 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.192 | 0.000 | 0.417 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.164 | 0.000 | 0.368 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.135 | 0.000 | 0.301 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.296 | 0.021 | 0.621 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.120 | 0.000 | 0.260 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.158 | 0.000 | 0.375 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.136 | 0.000 | 0.321 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.104 | 0.000 | 0.217 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.279 | 0.012 | 0.596 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.200 | 0.000 | 0.440 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.125 | 0.000 | 0.267 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.107 | 0.000 | 0.243 | 7 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.110 | 0.000 | 0.222 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.233 | 0.004 | 0.546 | 6 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.235 | 0.000 | 0.475 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.158 | 0.000 | 0.375 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.136 | 0.000 | 0.321 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.106 | 0.000 | 0.222 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.258 | 0.004 | 0.550 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.020 | 0.000 | 0.040 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.104 | 0.000 | 0.288 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.089 | 0.000 | 0.246 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.067 | 0.000 | 0.175 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.246 | 0.004 | 0.546 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.075 | 0.000 | 0.165 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.054 | 0.000 | 0.154 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.046 | 0.000 | 0.132 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.060 | 0.000 | 0.171 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.175 | 0.000 | 0.425 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.100 | 0.000 | 0.220 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.033 | 0.000 | 0.092 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.029 | 0.000 | 0.079 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.057 | 0.000 | 0.163 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.125 | 0.000 | 0.317 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.058 | 0.000 | 0.167 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.050 | 0.000 | 0.143 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.057 | 0.000 | 0.163 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.183 | 0.000 | 0.442 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.004 | 0.000 | 0.013 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.004 | 0.000 | 0.011 | 7 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.054 | 0.000 | 0.163 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.079 | 0.000 | 0.229 | 6 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.015 | 0.000 | 0.035 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.053 | 0.000 | 0.158 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.021 | 0.000 | 0.062 | 6 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.046 | 0.011 | 0.082 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.071 | 0.012 | 0.142 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.362 | 0.037 | 0.708 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.432 | 0.186 | 0.688 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.450 | 0.147 | 0.750 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.012 | 0.000 | 0.037 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.346 | 0.012 | 0.692 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.326 | 0.070 | 0.644 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.397 | 0.124 | 0.750 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.304 | 0.042 | 0.625 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.388 | 0.123 | 0.750 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.292 | 0.042 | 0.625 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.375 | 0.122 | 0.750 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.072 | 0.000 | 0.216 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.094 | 0.000 | 0.281 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.004 | 0.000 | 0.013 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.091 | 0.000 | 0.266 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.025 | 0.000 | 0.075 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.050 | 0.000 | 0.150 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.004 | 0.000 | 0.013 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.050 | 0.000 | 0.144 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.003 | 0.000 | 0.009 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.006 | 0.000 | 0.019 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.008 | 0.000 | 0.025 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.022 | 0.000 | 0.053 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.006 | 0.000 | 0.019 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.004 | 0.000 | 0.013 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.003 | 0.000 | 0.009 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.006 | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| hi | 0.003 | 0.002 | 0.000 | 0.004 | 0.000 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.014 | 0.040 | 0.007 | 0.002 | 0.000 |
| es | 0.144 | 0.000 | 0.000 | 0.002 | 0.129 |
| hi | 0.478 | 0.252 | 0.004 | 0.042 | 0.243 |
| sw | 0.614 | 0.504 | 0.326 | 0.000 | 0.579 |
| zh | 0.333 | 0.256 | 0.030 | 0.163 | 0.000 |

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
| en | 0.000 | 0.143 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 | 0.111 |
| hi | 0.250 | 0.429 | 0.000 | 0.000 | 0.333 |
| sw | 0.375 | 0.571 | 0.375 | 0.000 | 0.444 |
| zh | 0.125 | 0.571 | 0.000 | 0.000 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.639 | 0.050 |
| model_swap | 0.817 | 1.000 | 0.075 |
| quantization | 0.422 | 0.083 | 0.000 |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.983 | 0.197 |
| model_swap | 0.992 | 1.000 | 0.200 |
| quantization | 0.767 | 0.117 | 0.033 |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.706 | 0.100 |
| model_swap | 1.000 | 1.000 | 0.071 |
| quantization | 0.917 | 0.689 | 0.094 |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 0.507 |
| model_swap | 0.925 | 1.000 | 0.417 |
| quantization | 0.339 | 0.000 | 0.000 |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.667 | 0.247 |
| model_swap | 0.692 | 1.000 | 0.050 |
| quantization | 0.300 | 0.028 | 0.000 |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 0.693 |
| model_swap | 1.000 | 1.000 | 0.429 |
| quantization | 0.617 | 0.478 | 0.000 |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.789 | 0.213 |
| model_swap | 1.000 | 1.000 | 0.200 |
| quantization | 0.950 | 0.806 | 0.278 |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 0.947 |
| model_swap | 1.000 | 1.000 | 0.967 |
| quantization | 0.333 | 0.283 | 0.000 |
