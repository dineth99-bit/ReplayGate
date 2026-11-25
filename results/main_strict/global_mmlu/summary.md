# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.009 | -0.008 | -0.003 | -0.019 | -0.008 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.009 | -0.004 | -0.023 | 0.027 | -0.138 | -0.001 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.021 | -0.017 | -0.040 | 0.022 | -0.142 | 0.016 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.040 | 0.078 | -0.130 | 0.083 | -0.329 | -0.184 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.130 | 0.144 | 0.043 | 0.276 | -0.121 | -0.048 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.036 | -0.006 | -0.192 | 0.016 | -0.387 | -0.081 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.013 | 0.014 | 0.009 | 0.000 | 0.009 | 0.020 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.038 | 0.042 | 0.034 | 0.010 | 0.026 | -0.001 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.057 | 0.062 | 0.036 | 0.036 | 0.023 | 0.050 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.356 | 0.381 | 0.427 | 0.129 | 0.143 | 0.174 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.040 | -0.078 | 0.130 | -0.083 | 0.329 | 0.184 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.090 | 0.067 | 0.173 | 0.192 | 0.208 | 0.137 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.011 | 0.013 | 0.012 | -0.011 | 0.006 | -0.016 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.028 | 0.034 | 0.010 | 0.004 | -0.012 | -0.006 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.146 | 0.157 | 0.160 | 0.066 | 0.087 | 0.034 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.130 | -0.144 | -0.043 | -0.276 | 0.121 | 0.048 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.090 | -0.067 | -0.173 | -0.192 | -0.208 | -0.137 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.018 | 0.022 | 0.000 | -0.002 | 0.009 | -0.024 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.036 | 0.006 | 0.192 | -0.016 | 0.387 | 0.081 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.011 | 0.013 | -0.013 | 0.013 | 0.000 | 0.027 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.034 | -0.033 | -0.047 | 0.047 | -0.167 | 0.013 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.019 | -0.013 | -0.067 | 0.040 | -0.160 | 0.033 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.040 | 0.080 | -0.167 | 0.100 | -0.340 | -0.160 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.119 | 0.140 | -0.020 | 0.267 | -0.160 | -0.040 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.061 | -0.033 | -0.227 | 0.020 | -0.407 | -0.067 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.009 | 0.013 | -0.007 | -0.013 | 0.007 | -0.007 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.035 | 0.040 | 0.033 | 0.007 | 0.013 | -0.013 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.025 | 0.020 | 0.060 | 0.040 | 0.013 | 0.053 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.344 | 0.367 | 0.427 | 0.133 | 0.133 | 0.153 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.040 | -0.080 | 0.167 | -0.100 | 0.340 | 0.160 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.079 | 0.060 | 0.147 | 0.167 | 0.180 | 0.120 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.016 | -0.020 | 0.000 | -0.013 | 0.007 | 0.020 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.019 | 0.020 | 0.020 | 0.027 | -0.007 | 0.027 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.121 | 0.127 | 0.127 | 0.107 | 0.053 | 0.033 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.119 | -0.140 | 0.020 | -0.267 | 0.160 | 0.040 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.079 | -0.060 | -0.147 | -0.167 | -0.180 | -0.120 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.044 | 0.053 | 0.013 | 0.007 | 0.007 | -0.040 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.061 | 0.033 | 0.227 | -0.020 | 0.407 | 0.067 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.382 | 0.360 | 0.403 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.048 | 0.039 | 0.058 | 2000 |
| t | G0_raw_stale | random | 0.444 | 0.422 | 0.465 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.049 | 0.040 | 0.059 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.001 | 0.000 | 0.004 | 2000 |
| t | G1_stale_mcnemar | random | 0.065 | 0.055 | 0.077 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.972 | 0.963 | 0.978 | 2000 |
| t | G2_fresh_replay | amplified | 0.028 | 0.022 | 0.036 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.029 | 0.023 | 0.037 | 2000 |
| t | G2_fresh_replay | random | 0.030 | 0.024 | 0.039 | 2000 |
| t | G2_fresh_replay | replay | 0.030 | 0.024 | 0.039 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.015 | 0.010 | 0.021 | 2000 |
| t | G3L_per_language | - | 0.120 | 0.107 | 0.136 | 2000 |
| t | G3_representative | - | 0.043 | 0.035 | 0.053 | 2000 |
| t | G4_stratified | - | 0.012 | 0.008 | 0.018 | 2000 |
| t | G4_stratified_anytime | - | 0.004 | 0.002 | 0.007 | 2000 |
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
| t | G0_raw_stale | amplified | 0.826 | 0.632 | 0.979 | 12 | 1200 |
| t | G0_raw_stale | cross_rendered | 0.343 | 0.160 | 0.538 | 12 | 1200 |
| t | G0_raw_stale | random | 0.885 | 0.767 | 0.975 | 12 | 1200 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G1_stale_mcnemar | amplified | 0.579 | 0.359 | 0.794 | 12 | 1200 |
| t | G1_stale_mcnemar | cross_rendered | 0.091 | 0.007 | 0.242 | 12 | 1200 |
| t | G1_stale_mcnemar | random | 0.637 | 0.398 | 0.856 | 12 | 1200 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G2_fresh_replay | amplified | 0.492 | 0.265 | 0.722 | 12 | 1200 |
| t | G2_fresh_replay | cross_rendered | 0.152 | 0.038 | 0.318 | 12 | 1200 |
| t | G2_fresh_replay | random | 0.516 | 0.284 | 0.747 | 12 | 1200 |
| t | G2_fresh_replay | replay | 0.008 | 0.000 | 0.025 | 12 | 1200 |
| t | G2_fresh_replay | replay_fixed | 0.739 | 0.508 | 0.924 | 12 | 1200 |
| t | G3L_per_language | - | 0.912 | 0.797 | 0.994 | 12 | 1200 |
| t | G3_representative | - | 0.863 | 0.689 | 0.987 | 12 | 1200 |
| t | G4_stratified | - | 0.805 | 0.623 | 0.963 | 12 | 1200 |
| t | G4_stratified_anytime | - | 0.704 | 0.487 | 0.904 | 12 | 1200 |
| t | G4_stratified_fixed_alpha | - | 0.841 | 0.669 | 0.978 | 12 | 1200 |
| t0 | G0_raw_stale | amplified | 0.733 | 0.512 | 0.926 | 11 | 1100 |
| t0 | G0_raw_stale | cross_rendered | 0.337 | 0.124 | 0.565 | 11 | 1100 |
| t0 | G0_raw_stale | random | 0.846 | 0.654 | 0.989 | 11 | 1100 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | amplified | 0.426 | 0.181 | 0.692 | 11 | 1100 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.102 | 0.005 | 0.273 | 11 | 1100 |
| t0 | G1_stale_mcnemar | random | 0.513 | 0.257 | 0.766 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay_fixed | 0.989 | 0.967 | 1.000 | 11 | 1100 |
| t0 | G2_fresh_replay | amplified | 0.426 | 0.181 | 0.692 | 11 | 1100 |
| t0 | G2_fresh_replay | cross_rendered | 0.102 | 0.005 | 0.273 | 11 | 1100 |
| t0 | G2_fresh_replay | random | 0.513 | 0.257 | 0.766 | 11 | 1100 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G2_fresh_replay | replay_fixed | 0.989 | 0.967 | 1.000 | 11 | 1100 |
| t0 | G3L_per_language | - | 0.972 | 0.940 | 0.996 | 11 | 1100 |
| t0 | G3_representative | - | 0.937 | 0.866 | 0.996 | 11 | 1100 |
| t0 | G4_stratified | - | 0.970 | 0.910 | 1.000 | 11 | 1100 |
| t0 | G4_stratified_anytime | - | 0.734 | 0.521 | 0.920 | 11 | 1100 |
| t0 | G4_stratified_fixed_alpha | - | 0.980 | 0.940 | 1.000 | 11 | 1100 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.173 | 0.037 | 0.318 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.438 | 0.243 | 0.632 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.122 | 0.032 | 0.228 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.667 | 0.444 | 0.889 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.333 | 0.111 | 0.556 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.314 | 0.147 | 0.486 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.606 | 0.387 | 0.821 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.246 | 0.092 | 0.423 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.667 | 0.444 | 0.889 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.333 | 0.111 | 0.556 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.366 | 0.180 | 0.551 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.565 | 0.349 | 0.761 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.323 | 0.137 | 0.514 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.661 | 0.439 | 0.878 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.357 | 0.168 | 0.568 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.214 | 0.084 | 0.372 | 18 | 1800 |
| population | t | G3_representative | - | 0.091 | 0.006 | 0.216 | 18 | 1800 |
| population | t | G4_stratified | - | 0.303 | 0.140 | 0.482 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.265 | 0.108 | 0.448 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.288 | 0.130 | 0.462 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.218 | 0.064 | 0.397 | 18 | 1800 |
| population | t0 | G0_raw_stale | cross_rendered | 0.408 | 0.212 | 0.609 | 18 | 1800 |
| population | t0 | G0_raw_stale | random | 0.131 | 0.018 | 0.276 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay_fixed | 0.378 | 0.167 | 0.601 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | amplified | 0.371 | 0.184 | 0.576 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.549 | 0.329 | 0.766 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | random | 0.301 | 0.121 | 0.502 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.340 | 0.124 | 0.562 | 18 | 1800 |
| population | t0 | G2_fresh_replay | amplified | 0.371 | 0.184 | 0.576 | 18 | 1800 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.549 | 0.329 | 0.766 | 18 | 1800 |
| population | t0 | G2_fresh_replay | random | 0.301 | 0.121 | 0.502 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.340 | 0.124 | 0.562 | 18 | 1800 |
| population | t0 | G3L_per_language | - | 0.218 | 0.086 | 0.371 | 18 | 1800 |
| population | t0 | G3_representative | - | 0.038 | 0.002 | 0.083 | 18 | 1800 |
| population | t0 | G4_stratified | - | 0.352 | 0.148 | 0.569 | 18 | 1800 |
| population | t0 | G4_stratified_anytime | - | 0.251 | 0.103 | 0.427 | 18 | 1800 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.349 | 0.139 | 0.568 | 18 | 1800 |
| any_language | t | G0_raw_stale | amplified | 0.298 | 0.118 | 0.497 | 17 | 1700 |
| any_language | t | G0_raw_stale | cross_rendered | 0.699 | 0.518 | 0.855 | 17 | 1700 |
| any_language | t | G0_raw_stale | random | 0.268 | 0.104 | 0.445 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | amplified | 0.497 | 0.302 | 0.684 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.877 | 0.713 | 0.992 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | random | 0.488 | 0.277 | 0.695 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t | G2_fresh_replay | amplified | 0.566 | 0.364 | 0.755 | 17 | 1700 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.834 | 0.678 | 0.961 | 17 | 1700 |
| any_language | t | G2_fresh_replay | random | 0.576 | 0.359 | 0.775 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay | 0.935 | 0.812 | 1.000 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.294 | 0.114 | 0.491 | 17 | 1700 |
| any_language | t | G3L_per_language | - | 0.139 | 0.039 | 0.258 | 17 | 1700 |
| any_language | t | G3_representative | - | 0.332 | 0.135 | 0.535 | 17 | 1700 |
| any_language | t | G4_stratified | - | 0.216 | 0.078 | 0.378 | 17 | 1700 |
| any_language | t | G4_stratified_anytime | - | 0.373 | 0.174 | 0.571 | 17 | 1700 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.189 | 0.062 | 0.343 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | amplified | 0.372 | 0.167 | 0.579 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.704 | 0.501 | 0.883 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | random | 0.314 | 0.126 | 0.520 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.062 | 0.000 | 0.188 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.621 | 0.398 | 0.819 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.867 | 0.688 | 0.992 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | random | 0.582 | 0.359 | 0.791 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.070 | 0.000 | 0.203 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | amplified | 0.621 | 0.398 | 0.819 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.867 | 0.688 | 0.992 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | random | 0.582 | 0.359 | 0.791 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.070 | 0.000 | 0.203 | 16 | 1600 |
| any_language | t0 | G3L_per_language | - | 0.078 | 0.018 | 0.167 | 16 | 1600 |
| any_language | t0 | G3_representative | - | 0.293 | 0.104 | 0.508 | 16 | 1600 |
| any_language | t0 | G4_stratified | - | 0.086 | 0.000 | 0.229 | 16 | 1600 |
| any_language | t0 | G4_stratified_anytime | - | 0.334 | 0.155 | 0.531 | 16 | 1600 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.077 | 0.000 | 0.215 | 16 | 1600 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.176 | 0.009 | 0.394 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.614 | 0.368 | 0.840 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.122 | 0.000 | 0.264 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.393 | 0.160 | 0.628 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.881 | 0.681 | 0.991 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.310 | 0.033 | 0.590 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.464 | 0.220 | 0.701 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.823 | 0.609 | 0.972 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.433 | 0.179 | 0.697 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.136 | 0.002 | 0.336 | 9 | 900 |
| en | t | G3L_per_language | - | 0.024 | 0.000 | 0.058 | 9 | 900 |
| en | t | G3_representative | - | 0.029 | 0.000 | 0.067 | 9 | 900 |
| en | t | G4_stratified | - | 0.091 | 0.000 | 0.218 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.197 | 0.031 | 0.400 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.058 | 0.000 | 0.144 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.301 | 0.048 | 0.590 | 8 | 800 |
| en | t0 | G0_raw_stale | cross_rendered | 0.583 | 0.292 | 0.860 | 8 | 800 |
| en | t0 | G0_raw_stale | random | 0.123 | 0.001 | 0.353 | 8 | 800 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | amplified | 0.499 | 0.150 | 0.847 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.860 | 0.625 | 0.990 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | random | 0.330 | 0.095 | 0.637 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | amplified | 0.499 | 0.150 | 0.847 | 8 | 800 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.860 | 0.625 | 0.990 | 8 | 800 |
| en | t0 | G2_fresh_replay | random | 0.330 | 0.095 | 0.637 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G3L_per_language | - | 0.005 | 0.000 | 0.015 | 8 | 800 |
| en | t0 | G3_representative | - | 0.003 | 0.000 | 0.007 | 8 | 800 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G4_stratified_anytime | - | 0.076 | 0.010 | 0.186 | 8 | 800 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G0_raw_stale | amplified | 0.005 | 0.000 | 0.013 | 8 | 800 |
| es | t | G0_raw_stale | cross_rendered | 0.509 | 0.290 | 0.724 | 8 | 800 |
| es | t | G0_raw_stale | random | 0.031 | 0.000 | 0.094 | 8 | 800 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | amplified | 0.173 | 0.050 | 0.311 | 8 | 800 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.864 | 0.643 | 0.986 | 8 | 800 |
| es | t | G1_stale_mcnemar | random | 0.143 | 0.015 | 0.376 | 8 | 800 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G2_fresh_replay | amplified | 0.235 | 0.086 | 0.394 | 8 | 800 |
| es | t | G2_fresh_replay | cross_rendered | 0.782 | 0.557 | 0.945 | 8 | 800 |
| es | t | G2_fresh_replay | random | 0.268 | 0.079 | 0.509 | 8 | 800 |
| es | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| es | t | G2_fresh_replay | replay_fixed | 0.001 | 0.000 | 0.004 | 8 | 800 |
| es | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G3_representative | - | 0.125 | 0.000 | 0.375 | 8 | 800 |
| es | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G4_stratified_anytime | - | 0.044 | 0.000 | 0.114 | 8 | 800 |
| es | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t0 | G0_raw_stale | amplified | 0.030 | 0.000 | 0.084 | 7 | 700 |
| es | t0 | G0_raw_stale | cross_rendered | 0.491 | 0.223 | 0.787 | 7 | 700 |
| es | t0 | G0_raw_stale | random | 0.057 | 0.000 | 0.157 | 7 | 700 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | amplified | 0.326 | 0.090 | 0.623 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.840 | 0.577 | 0.987 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | random | 0.373 | 0.119 | 0.726 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | amplified | 0.326 | 0.090 | 0.623 | 7 | 700 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.840 | 0.577 | 0.987 | 7 | 700 |
| es | t0 | G2_fresh_replay | random | 0.373 | 0.119 | 0.726 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3L_per_language | - | 0.010 | 0.000 | 0.023 | 7 | 700 |
| es | t0 | G3_representative | - | 0.181 | 0.000 | 0.467 | 7 | 700 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G4_stratified_anytime | - | 0.177 | 0.000 | 0.406 | 7 | 700 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | amplified | 0.376 | 0.011 | 0.739 | 8 | 800 |
| zh | t | G0_raw_stale | cross_rendered | 0.654 | 0.394 | 0.894 | 8 | 800 |
| zh | t | G0_raw_stale | random | 0.321 | 0.000 | 0.605 | 8 | 800 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| zh | t | G1_stale_mcnemar | amplified | 0.475 | 0.168 | 0.758 | 8 | 800 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.871 | 0.647 | 0.995 | 8 | 800 |
| zh | t | G1_stale_mcnemar | random | 0.382 | 0.029 | 0.750 | 8 | 800 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| zh | t | G2_fresh_replay | amplified | 0.505 | 0.209 | 0.763 | 8 | 800 |
| zh | t | G2_fresh_replay | cross_rendered | 0.818 | 0.588 | 0.988 | 8 | 800 |
| zh | t | G2_fresh_replay | random | 0.444 | 0.141 | 0.750 | 8 | 800 |
| zh | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| zh | t | G2_fresh_replay | replay_fixed | 0.104 | 0.000 | 0.309 | 8 | 800 |
| zh | t | G3L_per_language | - | 0.151 | 0.000 | 0.335 | 8 | 800 |
| zh | t | G3_representative | - | 0.250 | 0.000 | 0.503 | 8 | 800 |
| zh | t | G4_stratified | - | 0.111 | 0.000 | 0.334 | 8 | 800 |
| zh | t | G4_stratified_anytime | - | 0.282 | 0.034 | 0.615 | 8 | 800 |
| zh | t | G4_stratified_fixed_alpha | - | 0.110 | 0.000 | 0.330 | 8 | 800 |
| zh | t0 | G0_raw_stale | amplified | 0.372 | 0.109 | 0.699 | 9 | 900 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.709 | 0.472 | 0.917 | 9 | 900 |
| zh | t0 | G0_raw_stale | random | 0.340 | 0.071 | 0.649 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.603 | 0.327 | 0.856 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.886 | 0.677 | 0.996 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | random | 0.536 | 0.229 | 0.841 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | amplified | 0.603 | 0.327 | 0.856 | 9 | 900 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.886 | 0.677 | 0.996 | 9 | 900 |
| zh | t0 | G2_fresh_replay | random | 0.536 | 0.229 | 0.841 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G3L_per_language | - | 0.119 | 0.010 | 0.257 | 9 | 900 |
| zh | t0 | G3_representative | - | 0.286 | 0.062 | 0.586 | 9 | 900 |
| zh | t0 | G4_stratified | - | 0.004 | 0.000 | 0.013 | 9 | 900 |
| zh | t0 | G4_stratified_anytime | - | 0.412 | 0.119 | 0.719 | 9 | 900 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| hi | t | G0_raw_stale | amplified | 0.125 | 0.000 | 0.372 | 8 | 800 |
| hi | t | G0_raw_stale | cross_rendered | 0.526 | 0.307 | 0.769 | 8 | 800 |
| hi | t | G0_raw_stale | random | 0.156 | 0.000 | 0.406 | 8 | 800 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| hi | t | G1_stale_mcnemar | amplified | 0.231 | 0.050 | 0.475 | 8 | 800 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.865 | 0.643 | 0.988 | 8 | 800 |
| hi | t | G1_stale_mcnemar | random | 0.266 | 0.024 | 0.595 | 8 | 800 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| hi | t | G2_fresh_replay | amplified | 0.304 | 0.095 | 0.550 | 8 | 800 |
| hi | t | G2_fresh_replay | cross_rendered | 0.787 | 0.568 | 0.952 | 8 | 800 |
| hi | t | G2_fresh_replay | random | 0.388 | 0.141 | 0.680 | 8 | 800 |
| hi | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| hi | t | G2_fresh_replay | replay_fixed | 0.120 | 0.000 | 0.357 | 8 | 800 |
| hi | t | G3L_per_language | - | 0.014 | 0.000 | 0.041 | 8 | 800 |
| hi | t | G3_representative | - | 0.250 | 0.000 | 0.625 | 8 | 800 |
| hi | t | G4_stratified | - | 0.055 | 0.000 | 0.165 | 8 | 800 |
| hi | t | G4_stratified_anytime | - | 0.145 | 0.009 | 0.348 | 8 | 800 |
| hi | t | G4_stratified_fixed_alpha | - | 0.051 | 0.000 | 0.154 | 8 | 800 |
| hi | t0 | G0_raw_stale | amplified | 0.170 | 0.000 | 0.503 | 6 | 600 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.458 | 0.142 | 0.782 | 6 | 600 |
| hi | t0 | G0_raw_stale | random | 0.225 | 0.000 | 0.558 | 6 | 600 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.288 | 0.017 | 0.622 | 6 | 600 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.813 | 0.507 | 0.983 | 6 | 600 |
| hi | t0 | G1_stale_mcnemar | random | 0.327 | 0.002 | 0.660 | 6 | 600 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t0 | G2_fresh_replay | amplified | 0.288 | 0.017 | 0.622 | 6 | 600 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.813 | 0.507 | 0.983 | 6 | 600 |
| hi | t0 | G2_fresh_replay | random | 0.327 | 0.002 | 0.660 | 6 | 600 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t0 | G3L_per_language | - | 0.008 | 0.000 | 0.025 | 6 | 600 |
| hi | t0 | G3_representative | - | 0.333 | 0.000 | 0.667 | 6 | 600 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t0 | G4_stratified_anytime | - | 0.082 | 0.000 | 0.245 | 6 | 600 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| sw | t | G0_raw_stale | amplified | 0.141 | 0.000 | 0.424 | 7 | 700 |
| sw | t | G0_raw_stale | cross_rendered | 0.557 | 0.304 | 0.801 | 7 | 700 |
| sw | t | G0_raw_stale | random | 0.179 | 0.000 | 0.464 | 7 | 700 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| sw | t | G1_stale_mcnemar | amplified | 0.239 | 0.039 | 0.524 | 7 | 700 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.851 | 0.600 | 0.991 | 7 | 700 |
| sw | t | G1_stale_mcnemar | random | 0.293 | 0.016 | 0.579 | 7 | 700 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| sw | t | G2_fresh_replay | amplified | 0.301 | 0.074 | 0.583 | 7 | 700 |
| sw | t | G2_fresh_replay | cross_rendered | 0.774 | 0.528 | 0.963 | 7 | 700 |
| sw | t | G2_fresh_replay | random | 0.367 | 0.083 | 0.699 | 7 | 700 |
| sw | t | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| sw | t | G2_fresh_replay | replay_fixed | 0.136 | 0.000 | 0.407 | 7 | 700 |
| sw | t | G3L_per_language | - | 0.016 | 0.000 | 0.047 | 7 | 700 |
| sw | t | G3_representative | - | 0.286 | 0.000 | 0.571 | 7 | 700 |
| sw | t | G4_stratified | - | 0.063 | 0.000 | 0.189 | 7 | 700 |
| sw | t | G4_stratified_anytime | - | 0.156 | 0.000 | 0.387 | 7 | 700 |
| sw | t | G4_stratified_fixed_alpha | - | 0.059 | 0.000 | 0.176 | 7 | 700 |
| sw | t0 | G0_raw_stale | amplified | 0.254 | 0.026 | 0.509 | 10 | 1000 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.638 | 0.401 | 0.857 | 10 | 1000 |
| sw | t0 | G0_raw_stale | random | 0.304 | 0.086 | 0.549 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.505 | 0.246 | 0.758 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.888 | 0.696 | 0.992 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | random | 0.568 | 0.282 | 0.850 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.012 | 0.000 | 0.036 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | amplified | 0.505 | 0.246 | 0.758 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.888 | 0.696 | 0.992 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | random | 0.568 | 0.282 | 0.850 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.012 | 0.000 | 0.036 | 10 | 1000 |
| sw | t0 | G3L_per_language | - | 0.094 | 0.013 | 0.226 | 10 | 1000 |
| sw | t0 | G3_representative | - | 0.367 | 0.133 | 0.639 | 10 | 1000 |
| sw | t0 | G4_stratified | - | 0.033 | 0.000 | 0.099 | 10 | 1000 |
| sw | t0 | G4_stratified_anytime | - | 0.379 | 0.143 | 0.632 | 10 | 1000 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.022 | 0.000 | 0.066 | 10 | 1000 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.240 | 0.883 | 0.130 | 0.941 | False | 0.884 | 0.132 |
| t | qwen3-8b | qwen3-8b-q8 | 0.236 | 0.890 | 0.175 | 0.940 | False | 0.888 | 0.188 |
| t | qwen3-8b | qwen3-8b-q4 | 0.219 | 0.858 | 0.148 | 0.921 | False | 0.860 | 0.152 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.214 | 0.885 | 0.105 | 0.908 | False | 0.887 | 0.102 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.298 | 0.902 | 0.086 | 0.903 | False | 0.901 | 0.088 |
| t | qwen3-8b | llama31-8b-bf16 | 0.361 | 0.786 | 0.326 | 0.904 | False | 0.788 | 0.319 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.193 | 0.850 | 0.110 | 0.910 | False | 0.849 | 0.111 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.298 | 0.902 | 0.075 | 0.903 | False | 0.903 | 0.074 |
| t | gemma3-12b | gemma3-12b-q8 | 0.297 | 0.903 | 0.046 | 0.921 | False | 0.902 | 0.046 |
| t | gemma3-12b | gemma3-12b-q4 | 0.345 | 0.896 | 0.073 | 0.924 | False | 0.896 | 0.074 |
| t | gemma3-12b | gemma3-12b-qat | 0.351 | 0.814 | 0.101 | 0.864 | False | 0.809 | 0.102 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.628 | 0.955 | 0.068 | 0.981 | False | 0.956 | 0.076 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.240 | 0.883 | 0.063 | 0.941 | False | 0.882 | 0.064 |
| t | gemma3-12b | llama31-8b-bf16 | 0.361 | 0.786 | 0.202 | 0.904 | False | 0.789 | 0.204 |
| t | llama31-8b | llama31-8b-bf16 | 0.361 | 0.786 | 0.288 | 0.904 | False | 0.785 | 0.288 |
| t | llama31-8b | llama31-8b-q8 | 0.379 | 0.794 | 0.300 | 0.896 | False | 0.797 | 0.301 |
| t | llama31-8b | llama31-8b-q4 | 0.389 | 0.786 | 0.251 | 0.880 | False | 0.786 | 0.247 |
| t | llama31-8b | llama32-3b-bf16 | 0.509 | 0.781 | 0.482 | 0.897 | False | 0.782 | 0.487 |
| t | llama31-8b | qwen3-8b-bf16 | 0.240 | 0.883 | 0.079 | 0.941 | False | 0.884 | 0.079 |
| t | llama31-8b | gemma3-12b-bf16 | 0.298 | 0.902 | 0.076 | 0.903 | False | 0.903 | 0.075 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.193 | 0.850 | 0.090 | 0.910 | False | 0.849 | 0.088 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.216 | 0.800 | 0.084 | 0.878 | False | 0.802 | 0.082 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.240 | 0.883 | 0.148 | 0.941 | False | 0.883 | 0.149 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.241 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.252 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.207 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.221 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.281 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.360 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.281 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.290 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.316 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.305 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.624 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.241 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.360 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.360 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.344 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.379 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.481 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.241 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.281 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.223 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.241 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.184 | 0.159 | 0.212 | 799 | 0.035 | 0.030 | 0.041 | 4777 | 0.292 | 594.043 |
| t | G2_fresh_replay | replay_fixed | 0.138 | 0.116 | 0.163 | 799 | 0.024 | 0.020 | 0.029 | 4777 | 0.745 | 385.335 |
| t | G3L_per_language | - | 0.447 | 0.413 | 0.481 | 799 | 0.097 | 0.089 | 0.106 | 4777 | 0.942 | 4000.000 |
| t | G3_representative | - | 0.203 | 0.176 | 0.232 | 799 | 0.037 | 0.032 | 0.043 | 4777 | 0.910 | 4000.000 |
| t | G4_stratified | - | 0.008 | 0.003 | 0.016 | 799 | 0.001 | 0.001 | 0.003 | 4777 | 0.788 | 4177.908 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4777 | 0.710 | 3174.033 |
| t | G4_stratified_fixed_alpha | - | 0.113 | 0.093 | 0.136 | 799 | 0.020 | 0.016 | 0.024 | 4777 | 0.892 | 4152.611 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.286 | 553.133 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.931 | 305.525 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.992 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.963 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.971 | 4135.543 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.778 | 3114.149 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4809 | 0.995 | 4114.388 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.067 | 0.220 | 0.664 | 0.997 | 15 |
| t | replay | 100 | 100.000 | 0.045 | 0.220 | 0.664 | 0.998 | 15 |
| t | replay | 200 | 189.268 | 0.028 | 0.216 | 0.661 | 0.995 | 15 |
| t | replay | 400 | 216.461 | 0.026 | 0.215 | 0.665 | 1.000 | 15 |
| t | replay | 800 | 228.856 | 0.024 | 0.213 | 0.662 | 0.998 | 15 |
| t | replay | 1600 | 280.554 | 0.022 | 0.206 | 0.662 | 0.998 | 15 |
| t | replay_fixed | 50 | 50.000 | 0.080 | 0.221 | 0.432 | 0.931 | 15 |
| t | replay_fixed | 100 | 91.396 | 0.062 | 0.220 | 0.386 | 0.973 | 15 |
| t | replay_fixed | 200 | 136.601 | 0.056 | 0.219 | 0.351 | 0.923 | 15 |
| t | replay_fixed | 400 | 139.819 | 0.057 | 0.219 | 0.358 | 0.875 | 15 |
| t | replay_fixed | 800 | 145.936 | 0.056 | 0.218 | 0.349 | 0.889 | 15 |
| t | replay_fixed | 1600 | 170.563 | 0.050 | 0.216 | 0.355 | 0.966 | 15 |
| t0 | replay | 50 | 50.000 | 0.050 | 0.322 | 0.611 | 1.000 | 15 |
| t0 | replay | 100 | 100.000 | 0.032 | 0.320 | 0.611 | 1.000 | 15 |
| t0 | replay | 200 | 186.601 | 0.017 | 0.319 | 0.611 | 1.000 | 15 |
| t0 | replay | 400 | 205.226 | 0.016 | 0.318 | 0.611 | 1.000 | 15 |
| t0 | replay | 800 | 216.339 | 0.016 | 0.318 | 0.611 | 1.000 | 15 |
| t0 | replay | 1600 | 261.562 | 0.011 | 0.310 | 0.611 | 1.000 | 15 |
| t0 | replay_fixed | 50 | 50.000 | 0.051 | 0.370 | 0.372 |  | 15 |
| t0 | replay_fixed | 100 | 88.434 | 0.042 | 0.370 | 0.336 |  | 15 |
| t0 | replay_fixed | 200 | 123.687 | 0.037 | 0.370 | 0.336 |  | 15 |
| t0 | replay_fixed | 400 | 124.842 | 0.038 | 0.370 | 0.335 |  | 15 |
| t0 | replay_fixed | 800 | 130.171 | 0.038 | 0.371 | 0.334 |  | 15 |
| t0 | replay_fixed | 1600 | 150.348 | 0.034 | 0.377 | 0.333 |  | 15 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.152 |
| t | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.152 |
| t | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 5 | 420 | 0.152 |
| t | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 480 | 0.152 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 480 | 0.152 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.014 | 0.000 | 0.042 | 6 | 480 | 0.152 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.017 | 0.000 | 0.050 | 5 | 420 | 0.152 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.121 | 0.000 | 0.364 | 7 | 480 | 0.152 |
| t | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.169 |
| t | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.169 |
| t | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 5 | 420 | 0.169 |
| t | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 480 | 0.169 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 480 | 0.169 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.021 | 0.000 | 0.064 | 6 | 480 | 0.169 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.026 | 0.000 | 0.077 | 5 | 420 | 0.169 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.124 | 0.000 | 0.371 | 7 | 480 | 0.169 |
| t | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.270 |
| t | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.270 |
| t | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 5 | 420 | 0.270 |
| t | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 480 | 0.270 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 480 | 0.270 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.022 | 0.000 | 0.067 | 6 | 480 | 0.270 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.027 | 0.000 | 0.080 | 5 | 420 | 0.270 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.133 | 0.000 | 0.400 | 7 | 480 | 0.270 |
| t | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.500 |
| t | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 6 | 480 | 0.500 |
| t | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 5 | 420 | 0.500 |
| t | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 480 | 0.500 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.006 | 0.000 | 0.017 | 6 | 480 | 0.500 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.029 | 0.000 | 0.075 | 6 | 480 | 0.500 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.034 | 0.000 | 0.090 | 5 | 420 | 0.500 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.129 | 0.000 | 0.376 | 7 | 480 | 0.500 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.142 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 4 | 360 | 0.142 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.142 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.142 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.142 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 4 | 360 | 0.142 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.142 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.142 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.156 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 4 | 360 | 0.156 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.156 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.156 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.156 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 4 | 360 | 0.156 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.156 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.156 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.246 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 4 | 360 | 0.246 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.246 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.246 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.246 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 4 | 360 | 0.246 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.015 | 0.000 | 0.044 | 8 | 600 | 0.246 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.027 | 0.000 | 0.081 | 8 | 540 | 0.246 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 6 | 420 | 0.467 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 4 | 360 | 0.467 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.467 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.467 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 6 | 420 | 0.467 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 4 | 360 | 0.467 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.019 | 0.000 | 0.056 | 8 | 600 | 0.467 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.098 | 0.000 | 0.294 | 8 | 540 | 0.467 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.123 | 0.023 | 0.256 | 8 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | es | 0.113 | 0.010 | 0.292 | 6 | 320 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | hi | 0.149 | 0.012 | 0.379 | 6 | 320 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | sw | 0.163 | 0.000 | 0.440 | 5 | 280 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | zh | 0.302 | 0.016 | 0.589 | 7 | 320 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 2000 |  | en | 0.028 | 0.000 | 0.066 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 2000 |  | es | 0.083 | 0.000 | 0.250 | 6 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 2000 |  | hi | 0.111 | 0.000 | 0.333 | 6 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 2000 |  | sw | 0.133 | 0.000 | 0.400 | 5 | 280 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 2000 |  | zh | 0.286 | 0.000 | 0.571 | 7 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 4000 |  | es | 0.083 | 0.000 | 0.250 | 6 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 4000 |  | hi | 0.111 | 0.000 | 0.333 | 6 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 4000 |  | sw | 0.133 | 0.000 | 0.400 | 5 | 280 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 4000 |  | zh | 0.286 | 0.000 | 0.571 | 7 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | es | 0.083 | 0.000 | 0.250 | 6 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | hi | 0.111 | 0.000 | 0.333 | 6 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | sw | 0.133 | 0.000 | 0.400 | 5 | 280 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | zh | 0.286 | 0.000 | 0.571 | 7 | 320 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.150 | 0.003 | 0.366 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.004 | 0.000 | 0.013 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.058 | 0.000 | 0.167 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.065 | 0.000 | 0.195 | 5 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.143 | 0.000 | 0.429 | 7 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.209 | 0.016 | 0.475 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.021 | 0.000 | 0.062 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.064 | 0.000 | 0.150 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.052 | 0.000 | 0.155 | 5 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.143 | 0.000 | 0.421 | 7 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.172 | 0.022 | 0.359 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.029 | 0.000 | 0.087 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.075 | 0.000 | 0.167 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.055 | 0.000 | 0.165 | 5 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.139 | 0.000 | 0.411 | 7 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.062 | 0.000 | 0.147 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.049 | 0.000 | 0.146 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.058 | 0.000 | 0.175 | 5 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.143 | 0.000 | 0.429 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.087 | 0.000 | 0.209 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.032 | 0.000 | 0.096 | 6 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.038 | 0.000 | 0.115 | 5 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.136 | 0.000 | 0.407 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.128 | 0.000 | 0.303 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.024 | 0.000 | 0.071 | 6 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.028 | 0.000 | 0.085 | 5 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.136 | 0.000 | 0.407 | 7 | 320 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.013 | 0.000 | 0.031 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.037 | 0.000 | 0.113 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.045 | 0.000 | 0.135 | 5 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.125 | 0.000 | 0.375 | 7 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.022 | 0.000 | 0.050 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.004 | 0.000 | 0.013 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.005 | 0.000 | 0.015 | 5 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.114 | 0.000 | 0.343 | 7 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.041 | 0.000 | 0.097 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.001 | 0.000 | 0.004 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.002 | 0.000 | 0.005 | 5 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.061 | 0.000 | 0.182 | 7 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.010 | 0.000 | 0.029 | 6 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.012 | 0.000 | 0.035 | 5 | 280 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.096 | 0.000 | 0.289 | 7 | 320 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.003 | 0.000 | 0.008 | 6 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.003 | 0.000 | 0.010 | 5 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.029 | 0.000 | 0.086 | 7 | 320 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 6 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 5 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.018 | 0.000 | 0.054 | 7 | 320 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.070 | 0.009 | 0.143 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.190 | 0.033 | 0.360 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.175 | 0.000 | 0.506 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.400 | 0.175 | 0.631 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.402 | 0.147 | 0.674 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.007 | 0.000 | 0.014 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.142 | 0.004 | 0.308 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.167 | 0.000 | 0.500 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.290 | 0.081 | 0.521 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.316 | 0.050 | 0.625 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.088 | 0.000 | 0.254 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.167 | 0.000 | 0.500 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.227 | 0.016 | 0.486 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.266 | 0.013 | 0.543 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.083 | 0.000 | 0.250 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.167 | 0.000 | 0.500 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.208 | 0.000 | 0.458 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.250 | 0.000 | 0.503 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.069 | 0.000 | 0.206 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.078 | 0.000 | 0.234 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.078 | 0.000 | 0.234 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.016 | 0.000 | 0.047 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.041 | 0.000 | 0.122 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.044 | 0.000 | 0.131 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.003 | 0.000 | 0.009 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.006 | 0.000 | 0.019 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.016 | 0.000 | 0.047 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 4 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.004 | 0.002 | 0.002 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| hi | 0.004 | 0.000 | 0.006 | 0.000 | 0.004 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.007 | 0.194 | 0.044 | 0.117 | 0.002 |
| es | 0.111 | 0.000 | 0.017 | 0.000 | 0.135 |
| hi | 0.348 | 0.317 | 0.002 | 0.000 | 0.250 |
| sw | 0.578 | 0.531 | 0.473 | 0.000 | 0.519 |
| zh | 0.231 | 0.302 | 0.037 | 0.024 | 0.000 |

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
| en | 0.000 | 0.286 | 0.167 | 0.100 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 | 0.111 |
| hi | 0.250 | 0.429 | 0.000 | 0.000 | 0.333 |
| sw | 0.375 | 0.571 | 0.500 | 0.000 | 0.444 |
| zh | 0.125 | 0.571 | 0.000 | 0.000 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.428 | 0.147 |
| model_swap | 0.825 | 0.983 | 0.060 |
| quantization | 0.794 | 0.000 | 0.050 |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.667 | 0.250 |
| model_swap | 1.000 | 0.983 | 0.207 |
| quantization | 0.950 | 0.211 | 0.150 |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.667 | 0.231 |
| model_swap | 1.000 | 0.950 | 0.223 |
| quantization | 1.000 | 0.661 | 0.417 |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 0.469 |
| model_swap | 0.983 | 1.000 | 0.357 |
| quantization | 0.433 | 0.000 | 0.083 |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.439 | 0.117 |
| model_swap | 0.658 | 0.767 | 0.004 |
| quantization | 0.511 | 0.000 | 0.000 |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.694 | 0.720 |
| model_swap | 1.000 | 1.000 | 0.463 |
| quantization | 0.972 | 0.372 | 0.444 |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.633 | 0.143 |
| model_swap | 1.000 | 0.933 | 0.113 |
| quantization | 1.000 | 0.633 | 0.172 |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 0.973 |
| model_swap | 1.000 | 1.000 | 0.988 |
| quantization | 0.656 | 0.639 | 0.294 |
