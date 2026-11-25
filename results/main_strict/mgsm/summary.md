# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_sw |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.003 | -0.004 | 0.001 | 0.000 | 0.017 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.010 | -0.013 | -0.003 | -0.001 | 0.050 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.008 | 0.002 | 0.014 | 0.042 | 0.117 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.046 | 0.069 | -0.001 | 0.033 | -0.659 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.099 | 0.100 | 0.111 | 0.259 | -0.451 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.027 | -0.017 | -0.059 | -0.022 | -0.322 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.000 | 0.000 | -0.004 | 0.008 | 0.011 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.011 | 0.010 | 0.006 | 0.021 | 0.021 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.022 | -0.029 | -0.002 | 0.032 | 0.033 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.082 | 0.063 | 0.152 | 0.164 | 0.307 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.046 | -0.069 | 0.001 | -0.033 | 0.659 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.054 | 0.031 | 0.112 | 0.226 | 0.208 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.019 | 0.022 | -0.014 | 0.022 | -0.001 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.040 | 0.013 | 0.019 | 0.437 | 0.001 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.125 | 0.078 | 0.344 | 0.339 | 0.491 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.099 | -0.100 | -0.111 | -0.259 | 0.451 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.054 | -0.031 | -0.112 | -0.226 | -0.208 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.004 | 0.001 | -0.002 | 0.043 | 0.050 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.027 | 0.017 | 0.059 | 0.022 | 0.322 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.004 | -0.007 | 0.013 | 0.000 | 0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.002 | -0.007 | 0.000 | 0.033 | 0.060 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.011 | 0.000 | 0.040 | 0.080 | 0.107 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.033 | 0.047 | 0.047 | 0.053 | -0.647 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.097 | 0.107 | 0.067 | 0.213 | -0.533 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.022 | -0.013 | -0.033 | -0.027 | -0.333 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.006 | -0.007 | 0.000 | 0.000 | -0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.044 | 0.053 | -0.020 | 0.020 | -0.013 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.005 | 0.007 | -0.020 | 0.020 | -0.027 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.079 | 0.067 | 0.100 | 0.140 | 0.307 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.033 | -0.047 | -0.047 | -0.053 | 0.647 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.064 | 0.060 | 0.020 | 0.160 | 0.113 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.015 | 0.013 | 0.020 | 0.027 | 0.013 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.027 | -0.013 | 0.060 | 0.507 | 0.060 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.101 | 0.053 | 0.273 | 0.340 | 0.600 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.097 | -0.107 | -0.067 | -0.213 | 0.533 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.064 | -0.060 | -0.020 | -0.160 | -0.113 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.016 | 0.013 | -0.013 | 0.060 | 0.087 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.022 | 0.013 | 0.033 | 0.027 | 0.333 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | random | 0.322 | 0.302 | 0.343 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 0.999 | 0.996 | 0.999 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.034 | 0.027 | 0.043 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.925 | 0.913 | 0.936 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.028 | 0.021 | 0.036 | 2000 |
| t | G2_fresh_replay | random | 0.024 | 0.018 | 0.032 | 2000 |
| t | G2_fresh_replay | replay | 0.020 | 0.015 | 0.027 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.018 | 0.013 | 0.025 | 2000 |
| t | G3L_per_language | - | 0.106 | 0.094 | 0.121 | 2000 |
| t | G3_representative | - | 0.043 | 0.035 | 0.052 | 2000 |
| t | G4_stratified | - | 0.012 | 0.008 | 0.018 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.006 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.030 | 0.024 | 0.039 | 2000 |
| t0 | G0_raw_stale | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | random | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | random | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.002 | 2000 |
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
| t | G0_raw_stale | cross_rendered | 0.433 | 0.162 | 0.713 | 9 | 900 |
| t | G0_raw_stale | random | 0.857 | 0.713 | 0.990 | 9 | 900 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t | G1_stale_mcnemar | cross_rendered | 0.280 | 0.057 | 0.558 | 9 | 900 |
| t | G1_stale_mcnemar | random | 0.669 | 0.404 | 0.914 | 9 | 900 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t | G2_fresh_replay | cross_rendered | 0.587 | 0.322 | 0.848 | 9 | 900 |
| t | G2_fresh_replay | random | 0.666 | 0.402 | 0.914 | 9 | 900 |
| t | G2_fresh_replay | replay | 0.297 | 0.089 | 0.561 | 9 | 900 |
| t | G2_fresh_replay | replay_fixed | 0.661 | 0.401 | 0.902 | 9 | 900 |
| t | G3L_per_language | - | 0.958 | 0.873 | 1.000 | 9 | 900 |
| t | G3_representative | - | 0.849 | 0.627 | 1.000 | 9 | 900 |
| t | G4_stratified | - | 0.903 | 0.721 | 0.998 | 9 | 900 |
| t | G4_stratified_anytime | - | 0.858 | 0.649 | 0.988 | 9 | 900 |
| t | G4_stratified_fixed_alpha | - | 0.922 | 0.773 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | cross_rendered | 0.375 | 0.141 | 0.644 | 11 | 1100 |
| t0 | G0_raw_stale | random | 0.894 | 0.758 | 0.985 | 11 | 1100 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.219 | 0.002 | 0.438 | 11 | 1100 |
| t0 | G1_stale_mcnemar | random | 0.598 | 0.376 | 0.807 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G2_fresh_replay | cross_rendered | 0.219 | 0.002 | 0.438 | 11 | 1100 |
| t0 | G2_fresh_replay | random | 0.598 | 0.376 | 0.807 | 11 | 1100 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| t0 | G3L_per_language | - | 0.995 | 0.987 | 1.000 | 11 | 1100 |
| t0 | G3_representative | - | 0.940 | 0.851 | 0.994 | 11 | 1100 |
| t0 | G4_stratified | - | 0.999 | 0.997 | 1.000 | 11 | 1100 |
| t0 | G4_stratified_anytime | - | 0.927 | 0.852 | 0.987 | 11 | 1100 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 11 | 1100 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | cross_rendered | 0.319 | 0.124 | 0.530 | 16 | 1600 |
| population | t | G0_raw_stale | random | 0.186 | 0.071 | 0.314 | 16 | 1600 |
| population | t | G0_raw_stale | replay | 0.562 | 0.312 | 0.812 | 16 | 1600 |
| population | t | G0_raw_stale | replay_fixed | 0.438 | 0.188 | 0.688 | 16 | 1600 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.405 | 0.187 | 0.624 | 16 | 1600 |
| population | t | G1_stale_mcnemar | random | 0.197 | 0.041 | 0.379 | 16 | 1600 |
| population | t | G1_stale_mcnemar | replay | 0.562 | 0.312 | 0.812 | 16 | 1600 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.438 | 0.188 | 0.688 | 16 | 1600 |
| population | t | G2_fresh_replay | cross_rendered | 0.251 | 0.086 | 0.439 | 16 | 1600 |
| population | t | G2_fresh_replay | random | 0.196 | 0.040 | 0.380 | 16 | 1600 |
| population | t | G2_fresh_replay | replay | 0.399 | 0.190 | 0.616 | 16 | 1600 |
| population | t | G2_fresh_replay | replay_fixed | 0.258 | 0.086 | 0.450 | 16 | 1600 |
| population | t | G3L_per_language | - | 0.270 | 0.088 | 0.456 | 16 | 1600 |
| population | t | G3_representative | - | 0.086 | 0.001 | 0.234 | 16 | 1600 |
| population | t | G4_stratified | - | 0.216 | 0.049 | 0.404 | 16 | 1600 |
| population | t | G4_stratified_anytime | - | 0.214 | 0.038 | 0.419 | 16 | 1600 |
| population | t | G4_stratified_fixed_alpha | - | 0.229 | 0.065 | 0.414 | 16 | 1600 |
| population | t0 | G0_raw_stale | cross_rendered | 0.382 | 0.186 | 0.604 | 18 | 1800 |
| population | t0 | G0_raw_stale | random | 0.108 | 0.031 | 0.206 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay_fixed | 0.389 | 0.167 | 0.611 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.477 | 0.256 | 0.699 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | random | 0.246 | 0.098 | 0.426 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.339 | 0.144 | 0.549 | 18 | 1800 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.477 | 0.256 | 0.699 | 18 | 1800 |
| population | t0 | G2_fresh_replay | random | 0.246 | 0.098 | 0.426 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay | 0.611 | 0.389 | 0.833 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.339 | 0.144 | 0.549 | 18 | 1800 |
| population | t0 | G3L_per_language | - | 0.183 | 0.039 | 0.354 | 18 | 1800 |
| population | t0 | G3_representative | - | 0.039 | 0.005 | 0.097 | 18 | 1800 |
| population | t0 | G4_stratified | - | 0.229 | 0.063 | 0.439 | 18 | 1800 |
| population | t0 | G4_stratified_anytime | - | 0.163 | 0.037 | 0.316 | 18 | 1800 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.249 | 0.079 | 0.456 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.638 | 0.422 | 0.835 | 17 | 1700 |
| any_language | t | G0_raw_stale | random | 0.283 | 0.137 | 0.454 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay | 0.882 | 0.706 | 1.000 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay_fixed | 0.118 | 0.000 | 0.294 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.734 | 0.528 | 0.911 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | random | 0.495 | 0.288 | 0.712 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay | 0.882 | 0.706 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.118 | 0.000 | 0.294 | 17 | 1700 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.534 | 0.328 | 0.735 | 17 | 1700 |
| any_language | t | G2_fresh_replay | random | 0.511 | 0.298 | 0.728 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay | 0.721 | 0.526 | 0.891 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.405 | 0.214 | 0.612 | 17 | 1700 |
| any_language | t | G3L_per_language | - | 0.085 | 0.021 | 0.164 | 17 | 1700 |
| any_language | t | G3_representative | - | 0.427 | 0.215 | 0.646 | 17 | 1700 |
| any_language | t | G4_stratified | - | 0.194 | 0.051 | 0.379 | 17 | 1700 |
| any_language | t | G4_stratified_anytime | - | 0.244 | 0.075 | 0.445 | 17 | 1700 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.168 | 0.041 | 0.319 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.581 | 0.351 | 0.789 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | random | 0.204 | 0.063 | 0.364 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | replay | 0.824 | 0.647 | 1.000 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.176 | 0.000 | 0.353 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.682 | 0.469 | 0.883 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | random | 0.436 | 0.234 | 0.643 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.824 | 0.647 | 1.000 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.131 | 0.000 | 0.298 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.682 | 0.469 | 0.883 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | random | 0.436 | 0.234 | 0.643 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | replay | 0.824 | 0.647 | 1.000 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.131 | 0.000 | 0.298 | 17 | 1700 |
| any_language | t0 | G3L_per_language | - | 0.011 | 0.001 | 0.025 | 17 | 1700 |
| any_language | t0 | G3_representative | - | 0.215 | 0.064 | 0.416 | 17 | 1700 |
| any_language | t0 | G4_stratified | - | 0.069 | 0.001 | 0.189 | 17 | 1700 |
| any_language | t0 | G4_stratified_anytime | - | 0.099 | 0.017 | 0.215 | 17 | 1700 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.076 | 0.000 | 0.205 | 17 | 1700 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | cross_rendered | 0.487 | 0.153 | 0.820 | 6 | 600 |
| en | t | G0_raw_stale | random | 0.200 | 0.000 | 0.400 | 6 | 600 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.582 | 0.248 | 0.915 | 6 | 600 |
| en | t | G1_stale_mcnemar | random | 0.328 | 0.003 | 0.658 | 6 | 600 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t | G2_fresh_replay | cross_rendered | 0.492 | 0.160 | 0.825 | 6 | 600 |
| en | t | G2_fresh_replay | random | 0.342 | 0.008 | 0.675 | 6 | 600 |
| en | t | G2_fresh_replay | replay | 0.638 | 0.312 | 0.950 | 6 | 600 |
| en | t | G2_fresh_replay | replay_fixed | 0.388 | 0.073 | 0.722 | 6 | 600 |
| en | t | G3L_per_language | - | 0.063 | 0.000 | 0.190 | 6 | 600 |
| en | t | G3_representative | - | 0.178 | 0.000 | 0.512 | 6 | 600 |
| en | t | G4_stratified | - | 0.140 | 0.000 | 0.413 | 6 | 600 |
| en | t | G4_stratified_anytime | - | 0.175 | 0.000 | 0.488 | 6 | 600 |
| en | t | G4_stratified_fixed_alpha | - | 0.112 | 0.000 | 0.335 | 6 | 600 |
| en | t0 | G0_raw_stale | cross_rendered | 0.665 | 0.330 | 0.998 | 6 | 600 |
| en | t0 | G0_raw_stale | random | 0.127 | 0.000 | 0.363 | 6 | 600 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.698 | 0.333 | 1.000 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | random | 0.302 | 0.020 | 0.632 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.698 | 0.333 | 1.000 | 6 | 600 |
| en | t0 | G2_fresh_replay | random | 0.302 | 0.020 | 0.632 | 6 | 600 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G4_stratified_anytime | - | 0.008 | 0.000 | 0.025 | 6 | 600 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| es | t | G0_raw_stale | cross_rendered | 0.328 | 0.000 | 0.696 | 5 | 500 |
| es | t | G0_raw_stale | random | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.498 | 0.100 | 0.896 | 5 | 500 |
| es | t | G1_stale_mcnemar | random | 0.036 | 0.000 | 0.100 | 5 | 500 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G2_fresh_replay | cross_rendered | 0.290 | 0.000 | 0.686 | 5 | 500 |
| es | t | G2_fresh_replay | random | 0.048 | 0.000 | 0.124 | 5 | 500 |
| es | t | G2_fresh_replay | replay | 0.566 | 0.192 | 0.940 | 5 | 500 |
| es | t | G2_fresh_replay | replay_fixed | 0.088 | 0.000 | 0.264 | 5 | 500 |
| es | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t0 | G0_raw_stale | cross_rendered | 0.416 | 0.130 | 0.714 | 7 | 700 |
| es | t0 | G0_raw_stale | random | 0.106 | 0.001 | 0.309 | 7 | 700 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.656 | 0.341 | 0.914 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | random | 0.286 | 0.061 | 0.569 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.656 | 0.341 | 0.914 | 7 | 700 |
| es | t0 | G2_fresh_replay | random | 0.286 | 0.061 | 0.569 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3_representative | - | 0.086 | 0.007 | 0.224 | 7 | 700 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G4_stratified_anytime | - | 0.027 | 0.000 | 0.067 | 7 | 700 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | cross_rendered | 0.653 | 0.410 | 0.862 | 12 | 1200 |
| zh | t | G0_raw_stale | random | 0.209 | 0.062 | 0.361 | 12 | 1200 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.790 | 0.581 | 0.997 | 12 | 1200 |
| zh | t | G1_stale_mcnemar | random | 0.455 | 0.211 | 0.688 | 12 | 1200 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| zh | t | G2_fresh_replay | cross_rendered | 0.523 | 0.285 | 0.749 | 12 | 1200 |
| zh | t | G2_fresh_replay | random | 0.479 | 0.227 | 0.722 | 12 | 1200 |
| zh | t | G2_fresh_replay | replay | 0.772 | 0.562 | 0.938 | 12 | 1200 |
| zh | t | G2_fresh_replay | replay_fixed | 0.401 | 0.177 | 0.626 | 12 | 1200 |
| zh | t | G3L_per_language | - | 0.096 | 0.000 | 0.193 | 12 | 1200 |
| zh | t | G3_representative | - | 0.355 | 0.107 | 0.604 | 12 | 1200 |
| zh | t | G4_stratified | - | 0.209 | 0.008 | 0.413 | 12 | 1200 |
| zh | t | G4_stratified_anytime | - | 0.271 | 0.053 | 0.508 | 12 | 1200 |
| zh | t | G4_stratified_fixed_alpha | - | 0.188 | 0.005 | 0.379 | 12 | 1200 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.625 | 0.354 | 0.856 | 11 | 1100 |
| zh | t0 | G0_raw_stale | random | 0.150 | 0.025 | 0.305 | 11 | 1100 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.781 | 0.545 | 0.997 | 11 | 1100 |
| zh | t0 | G1_stale_mcnemar | random | 0.428 | 0.188 | 0.671 | 11 | 1100 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.781 | 0.545 | 0.997 | 11 | 1100 |
| zh | t0 | G2_fresh_replay | random | 0.428 | 0.188 | 0.671 | 11 | 1100 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| zh | t0 | G3L_per_language | - | 0.015 | 0.000 | 0.035 | 11 | 1100 |
| zh | t0 | G3_representative | - | 0.150 | 0.012 | 0.360 | 11 | 1100 |
| zh | t0 | G4_stratified | - | 0.009 | 0.000 | 0.025 | 11 | 1100 |
| zh | t0 | G4_stratified_anytime | - | 0.153 | 0.029 | 0.321 | 11 | 1100 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.005 | 0.000 | 0.014 | 11 | 1100 |
| sw | t | G0_raw_stale | cross_rendered | 0.677 | 0.429 | 0.907 | 11 | 1100 |
| sw | t | G0_raw_stale | random | 0.328 | 0.134 | 0.536 | 11 | 1100 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.773 | 0.545 | 1.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | random | 0.576 | 0.330 | 0.820 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G2_fresh_replay | cross_rendered | 0.551 | 0.311 | 0.781 | 11 | 1100 |
| sw | t | G2_fresh_replay | random | 0.595 | 0.346 | 0.838 | 11 | 1100 |
| sw | t | G2_fresh_replay | replay | 0.778 | 0.564 | 0.958 | 11 | 1100 |
| sw | t | G2_fresh_replay | replay_fixed | 0.414 | 0.175 | 0.669 | 11 | 1100 |
| sw | t | G3L_per_language | - | 0.097 | 0.000 | 0.199 | 11 | 1100 |
| sw | t | G3_representative | - | 0.536 | 0.265 | 0.808 | 11 | 1100 |
| sw | t | G4_stratified | - | 0.223 | 0.009 | 0.443 | 11 | 1100 |
| sw | t | G4_stratified_anytime | - | 0.281 | 0.065 | 0.540 | 11 | 1100 |
| sw | t | G4_stratified_fixed_alpha | - | 0.199 | 0.008 | 0.403 | 11 | 1100 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.590 | 0.325 | 0.843 | 10 | 1000 |
| sw | t0 | G0_raw_stale | random | 0.246 | 0.057 | 0.484 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.759 | 0.501 | 0.941 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | random | 0.484 | 0.220 | 0.744 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.759 | 0.501 | 0.941 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | random | 0.484 | 0.220 | 0.744 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t0 | G3L_per_language | - | 0.012 | 0.000 | 0.035 | 10 | 1000 |
| sw | t0 | G3_representative | - | 0.360 | 0.113 | 0.652 | 10 | 1000 |
| sw | t0 | G4_stratified | - | 0.009 | 0.000 | 0.027 | 10 | 1000 |
| sw | t0 | G4_stratified_anytime | - | 0.129 | 0.000 | 0.318 | 10 | 1000 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.005 | 0.000 | 0.015 | 10 | 1000 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.092 | 0.737 | 0.311 | 0.778 | False | 0.739 | 0.313 |
| t | qwen3-8b | qwen3-8b-q8 | 0.089 | 0.759 | 0.336 | 0.774 | False | 0.758 | 0.329 |
| t | qwen3-8b | qwen3-8b-q4 | 0.071 | 0.762 | 0.236 | 0.684 | False | 0.763 | 0.234 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.093 | 0.824 | 0.206 | 0.865 | False | 0.823 | 0.205 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.123 | 0.564 | 0.109 | 0.752 | False | 0.563 | 0.108 |
| t | qwen3-8b | llama31-8b-bf16 | 0.194 | 0.600 | 0.263 | 0.807 | False | 0.600 | 0.259 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.058 | 0.705 | 0.145 | 0.810 | False | 0.708 | 0.142 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.123 | 0.564 | 0.140 | 0.752 | False | 0.561 | 0.143 |
| t | gemma3-12b | gemma3-12b-q8 | 0.107 | 0.602 | 0.144 | 0.774 | False | 0.600 | 0.139 |
| t | gemma3-12b | gemma3-12b-q4 | 0.157 | 0.690 | 0.163 | 0.798 | False | 0.690 | 0.168 |
| t | gemma3-12b | gemma3-12b-qat | 0.119 | 0.612 | 0.154 | 0.844 | False | 0.610 | 0.159 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.219 | 0.692 | 0.324 | 0.864 | False | 0.696 | 0.327 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.092 | 0.737 | 0.161 | 0.778 | False | 0.734 | 0.156 |
| t | gemma3-12b | llama31-8b-bf16 | 0.194 | 0.600 | 0.288 | 0.807 | False | 0.603 | 0.287 |
| t | llama31-8b | llama31-8b-bf16 | 0.194 | 0.600 | 0.193 | 0.807 | False | 0.597 | 0.193 |
| t | llama31-8b | llama31-8b-q8 | 0.176 | 0.585 | 0.220 | 0.805 | False | 0.582 | 0.220 |
| t | llama31-8b | llama31-8b-q4 | 0.215 | 0.699 | 0.245 | 0.787 | False | 0.702 | 0.244 |
| t | llama31-8b | llama32-3b-bf16 | 0.312 | 0.705 | 0.483 | 0.844 | False | 0.706 | 0.480 |
| t | llama31-8b | qwen3-8b-bf16 | 0.092 | 0.737 | 0.095 | 0.778 | False | 0.735 | 0.100 |
| t | llama31-8b | gemma3-12b-bf16 | 0.123 | 0.564 | 0.077 | 0.752 | False | 0.556 | 0.079 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.058 | 0.705 | 0.140 | 0.810 | False | 0.708 | 0.140 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.058 | 0.634 | 0.183 | 0.776 | False | 0.633 | 0.172 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.092 | 0.737 | 0.199 | 0.778 | False | 0.737 | 0.192 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.074 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.070 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.071 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.084 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.106 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.051 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.106 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.100 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.150 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.111 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.185 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.074 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.185 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.197 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.271 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.074 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.106 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.051 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.067 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.074 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.161 | 0.137 | 0.188 | 800 | 0.030 | 0.025 | 0.035 | 4768 | 0.509 | 275.240 |
| t | G2_fresh_replay | replay_fixed | 0.165 | 0.141 | 0.192 | 800 | 0.029 | 0.025 | 0.034 | 4768 | 0.846 | 278.446 |
| t | G3L_per_language | - | 0.468 | 0.433 | 0.502 | 800 | 0.105 | 0.097 | 0.114 | 4768 | 0.991 | 4000.000 |
| t | G3_representative | - | 0.216 | 0.189 | 0.246 | 800 | 0.042 | 0.036 | 0.048 | 4768 | 0.942 | 4000.000 |
| t | G4_stratified | - | 0.006 | 0.003 | 0.015 | 800 | 0.001 | 0.000 | 0.002 | 4768 | 0.956 | 4127.635 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4768 | 0.935 | 2865.452 |
| t | G4_stratified_fixed_alpha | - | 0.154 | 0.130 | 0.180 | 800 | 0.027 | 0.023 | 0.032 | 4768 | 0.979 | 4116.019 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.298 | 225.368 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.931 | 184.630 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.991 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.954 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.928 | 4076.957 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.830 | 2819.877 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4819 | 0.991 | 4070.136 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 49.996 | 0.080 | 0.132 | 0.456 | 0.959 | 15 |
| t | replay | 100 | 85.221 | 0.061 | 0.122 | 0.411 | 0.933 | 15 |
| t | replay | 200 | 95.662 | 0.060 | 0.119 | 0.397 | 0.930 | 15 |
| t | replay | 400 | 109.277 | 0.058 | 0.120 | 0.402 | 0.920 | 15 |
| t | replay | 800 | 134.489 | 0.057 | 0.120 | 0.379 | 0.902 | 15 |
| t | replay | 1600 | 153.681 | 0.052 | 0.118 | 0.367 | 0.944 | 15 |
| t | replay_fixed | 50 | 48.611 | 0.077 | 0.151 | 0.257 | 0.952 | 15 |
| t | replay_fixed | 100 | 77.582 | 0.065 | 0.148 | 0.267 | 0.967 | 15 |
| t | replay_fixed | 200 | 100.675 | 0.061 | 0.148 | 0.261 | 1.000 | 15 |
| t | replay_fixed | 400 | 107.676 | 0.057 | 0.149 | 0.271 | 1.000 | 15 |
| t | replay_fixed | 800 | 130.285 | 0.053 | 0.158 | 0.283 | 0.947 | 15 |
| t | replay_fixed | 1600 | 148.416 | 0.052 | 0.163 | 0.323 | 0.965 | 15 |
| t0 | replay | 50 | 49.884 | 0.052 | 0.357 | 0.611 | 1.000 | 15 |
| t0 | replay | 100 | 76.868 | 0.037 | 0.358 | 0.611 | 1.000 | 15 |
| t0 | replay | 200 | 78.598 | 0.037 | 0.357 | 0.611 | 1.000 | 15 |
| t0 | replay | 400 | 94.064 | 0.034 | 0.350 | 0.611 | 1.000 | 15 |
| t0 | replay | 800 | 112.604 | 0.028 | 0.341 | 0.611 | 1.000 | 15 |
| t0 | replay | 1600 | 122.391 | 0.022 | 0.335 | 0.611 | 1.000 | 15 |
| t0 | replay_fixed | 50 | 45.155 | 0.060 | 0.387 | 0.321 |  | 15 |
| t0 | replay_fixed | 100 | 66.748 | 0.053 | 0.385 | 0.340 |  | 15 |
| t0 | replay_fixed | 200 | 78.944 | 0.051 | 0.389 | 0.340 |  | 15 |
| t0 | replay_fixed | 400 | 86.175 | 0.044 | 0.392 | 0.364 |  | 15 |
| t0 | replay_fixed | 800 | 101.551 | 0.036 | 0.399 | 0.372 |  | 15 |
| t0 | replay_fixed | 1600 | 111.609 | 0.029 | 0.403 | 0.387 |  | 15 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.419 | 0.008 | 0.829 | 4 | 300 | 0.172 |
| t | 0.500 | G2_fresh_replay | sw | 0.638 | 0.380 | 0.889 | 9 | 660 | 0.172 |
| t | 0.500 | G2_fresh_replay | zh | 0.675 | 0.436 | 0.868 | 11 | 720 | 0.172 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.172 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.163 | 0.039 | 0.328 | 9 | 660 | 0.172 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.147 | 0.008 | 0.289 | 11 | 720 | 0.172 |
| t | 0.700 | G2_fresh_replay | es | 0.429 | 0.000 | 0.858 | 4 | 300 | 0.188 |
| t | 0.700 | G2_fresh_replay | sw | 0.672 | 0.409 | 0.917 | 9 | 660 | 0.188 |
| t | 0.700 | G2_fresh_replay | zh | 0.724 | 0.480 | 0.909 | 11 | 720 | 0.188 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.188 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.196 | 0.056 | 0.398 | 9 | 660 | 0.188 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.182 | 0.000 | 0.364 | 11 | 720 | 0.188 |
| t | 0.900 | G2_fresh_replay | es | 0.498 | 0.050 | 0.946 | 4 | 300 | 0.281 |
| t | 0.900 | G2_fresh_replay | sw | 0.735 | 0.467 | 0.965 | 9 | 660 | 0.281 |
| t | 0.900 | G2_fresh_replay | zh | 0.783 | 0.541 | 0.961 | 11 | 720 | 0.281 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.281 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.261 | 0.083 | 0.522 | 9 | 660 | 0.281 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.215 | 0.005 | 0.427 | 11 | 720 | 0.281 |
| t | 0.970 | G2_fresh_replay | es | 0.677 | 0.408 | 0.946 | 4 | 300 | 0.492 |
| t | 0.970 | G2_fresh_replay | sw | 0.822 | 0.654 | 0.965 | 9 | 660 | 0.492 |
| t | 0.970 | G2_fresh_replay | zh | 0.864 | 0.715 | 0.973 | 11 | 720 | 0.492 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.492 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.257 | 0.078 | 0.517 | 9 | 660 | 0.492 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.211 | 0.006 | 0.421 | 11 | 720 | 0.492 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.115 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.115 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.115 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.115 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.115 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.115 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.121 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.121 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.121 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.121 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.121 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.121 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.176 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.176 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.176 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.176 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.176 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.176 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.337 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.337 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.337 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.337 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.060 | 0.000 | 0.181 | 8 | 600 | 0.337 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.055 | 0.000 | 0.152 | 10 | 660 | 0.337 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.245 | 0.000 | 0.600 | 5 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 1000 |  | es | 0.006 | 0.000 | 0.019 | 4 | 200 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 1000 |  | sw | 0.528 | 0.231 | 0.853 | 9 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 1000 |  | zh | 0.445 | 0.184 | 0.711 | 11 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | en | 0.210 | 0.000 | 0.600 | 5 | 240 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | es | 0.006 | 0.000 | 0.019 | 4 | 200 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | sw | 0.511 | 0.217 | 0.833 | 9 | 440 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | zh | 0.405 | 0.139 | 0.673 | 11 | 480 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | en | 0.200 | 0.000 | 0.600 | 5 | 240 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | sw | 0.510 | 0.217 | 0.832 | 9 | 440 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | zh | 0.366 | 0.098 | 0.636 | 11 | 480 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 8000 |  | en | 0.200 | 0.000 | 0.600 | 5 | 240 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | sw | 0.510 | 0.217 | 0.832 | 9 | 440 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | zh | 0.357 | 0.089 | 0.627 | 11 | 480 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.240 | 0.000 | 0.600 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.389 | 0.133 | 0.694 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.336 | 0.105 | 0.586 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.260 | 0.000 | 0.570 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.358 | 0.114 | 0.650 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.325 | 0.095 | 0.564 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.225 | 0.000 | 0.540 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.331 | 0.083 | 0.622 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.305 | 0.082 | 0.550 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.180 | 0.000 | 0.540 | 5 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.333 | 0.097 | 0.633 | 9 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.268 | 0.041 | 0.511 | 11 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.155 | 0.000 | 0.465 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.283 | 0.081 | 0.570 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.236 | 0.009 | 0.473 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.155 | 0.000 | 0.450 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.233 | 0.056 | 0.467 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.216 | 0.018 | 0.421 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.170 | 0.000 | 0.510 | 5 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.278 | 0.092 | 0.553 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.230 | 0.005 | 0.457 | 11 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.105 | 0.000 | 0.315 | 5 | 240 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.150 | 0.031 | 0.311 | 9 | 440 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.145 | 0.000 | 0.291 | 11 | 480 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.090 | 0.000 | 0.270 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.142 | 0.028 | 0.286 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.134 | 0.000 | 0.270 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.110 | 0.000 | 0.330 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.167 | 0.042 | 0.333 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.134 | 0.000 | 0.268 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.035 | 0.000 | 0.105 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.042 | 0.003 | 0.097 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.048 | 0.000 | 0.095 | 11 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.015 | 0.000 | 0.045 | 5 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.008 | 0.000 | 0.020 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.014 | 0.000 | 0.030 | 11 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.020 | 0.000 | 0.060 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.207 | 0.054 | 0.379 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.368 | 0.138 | 0.609 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.290 | 0.125 | 0.483 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.079 | 0.004 | 0.196 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.275 | 0.053 | 0.538 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.155 | 0.010 | 0.380 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.043 | 0.000 | 0.129 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.246 | 0.037 | 0.533 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.130 | 0.000 | 0.360 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.208 | 0.000 | 0.500 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.100 | 0.000 | 0.300 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.028 | 0.000 | 0.084 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.025 | 0.000 | 0.070 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.028 | 0.000 | 0.078 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.025 | 0.000 | 0.065 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.022 | 0.000 | 0.066 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.017 | 0.000 | 0.052 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.016 | 0.000 | 0.047 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.013 | 0.000 | 0.037 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.019 | 0.000 | 0.056 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.015 | 0.000 | 0.045 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.009 | 0.000 | 0.028 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.007 | 0.000 | 0.022 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.013 | 0.000 | 0.038 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.010 | 0.000 | 0.030 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.003 | 0.000 | 0.009 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.003 | 0.000 | 0.008 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.064 | 0.080 | 0.047 | 0.057 |
| es | 0.142 | 0.173 | 0.076 | 0.068 |
| sw | 0.297 | 0.553 | 0.536 | 0.328 |
| zh | 0.281 | 0.360 | 0.145 | 0.233 |

## Language transfer: t_cross_rendered

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.061 | 0.520 | 0.359 | 0.267 |
| es | 0.067 | 0.167 | 0.195 | 0.181 |
| sw | 0.467 | 0.697 | 0.524 | 0.506 |
| zh | 0.436 | 0.440 | 0.568 | 0.237 |

## Language transfer: t0_native

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t0_cross_rendered

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.000 | 0.143 | 0.200 | 0.091 |
| es | 0.000 | 0.000 | 0.100 | 0.091 |
| sw | 0.167 | 0.571 | 0.000 | 0.545 |
| zh | 0.000 | 0.286 | 0.400 | 0.000 |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.633 | 0.578 |
| model_swap | 1.000 | 1.000 | 0.483 |
| quantization | 0.922 | 0.494 | 0.750 |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.656 | 0.428 |
| model_swap | 1.000 | 0.958 | 0.422 |
| quantization | 0.956 | 0.667 | 0.650 |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.489 | 0.528 |
| model_swap | 1.000 | 0.983 | 0.161 |
| quantization | 0.600 | 0.161 | 0.517 |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.711 | 0.646 |
| model_swap | 1.000 | 1.000 | 0.583 |
| quantization | 1.000 | 0.317 | 0.500 |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.628 | 0.450 |
| model_swap | 0.794 | 0.975 | 0.478 |
| quantization | 0.771 | 0.639 | 0.667 |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.872 |
| quantization | 0.779 | 0.144 | 0.500 |
