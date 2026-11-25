# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_sw |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.004 | -0.006 | 0.002 | 0.000 | 0.007 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.007 | -0.013 | -0.002 | -0.001 | 0.207 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.012 | 0.002 | 0.017 | 0.041 | 0.310 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.028 | 0.042 | 0.001 | 0.033 | -0.447 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.103 | 0.100 | 0.108 | 0.251 | -0.240 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.024 | -0.017 | -0.057 | -0.043 | -0.121 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.002 | 0.002 | -0.004 | 0.008 | 0.011 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.022 | 0.023 | 0.006 | 0.021 | 0.022 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.005 | -0.009 | -0.002 | 0.032 | 0.030 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.103 | 0.090 | 0.144 | 0.164 | 0.278 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.028 | -0.042 | -0.001 | -0.033 | 0.447 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.075 | 0.058 | 0.107 | 0.218 | 0.207 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.018 | 0.021 | -0.011 | 0.019 | -0.001 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.036 | 0.012 | 0.013 | 0.393 | 0.000 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.108 | 0.068 | 0.287 | 0.346 | 0.300 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.103 | -0.100 | -0.108 | -0.251 | 0.240 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.075 | -0.058 | -0.107 | -0.218 | -0.207 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.003 | 0.000 | -0.004 | 0.044 | 0.013 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.024 | 0.017 | 0.057 | 0.043 | 0.121 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.004 | -0.007 | 0.013 | 0.000 | 0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | 0.003 | -0.007 | 0.000 | 0.033 | 0.287 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.016 | 0.000 | 0.040 | 0.080 | 0.360 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.027 | 0.033 | 0.047 | 0.053 | -0.387 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.101 | 0.107 | 0.060 | 0.213 | -0.280 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.019 | -0.013 | -0.033 | -0.053 | -0.093 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.006 | -0.007 | 0.000 | 0.000 | -0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.049 | 0.060 | -0.020 | 0.020 | -0.013 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.016 | 0.020 | -0.020 | 0.020 | -0.033 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.089 | 0.080 | 0.100 | 0.140 | 0.240 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.027 | -0.033 | -0.047 | -0.053 | 0.387 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.074 | 0.073 | 0.013 | 0.160 | 0.107 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.014 | 0.013 | 0.020 | 0.020 | 0.007 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.024 | -0.013 | 0.067 | 0.447 | 0.067 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.090 | 0.053 | 0.200 | 0.340 | 0.367 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.101 | -0.107 | -0.060 | -0.213 | 0.280 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.074 | -0.073 | -0.013 | -0.160 | -0.107 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.014 | 0.013 | -0.013 | 0.067 | 0.013 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.019 | 0.013 | 0.033 | 0.053 | 0.093 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | random | 0.321 | 0.300 | 0.341 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.997 | 1.000 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.039 | 0.031 | 0.048 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.925 | 0.913 | 0.936 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.025 | 0.019 | 0.033 | 2000 |
| t | G2_fresh_replay | random | 0.029 | 0.022 | 0.037 | 2000 |
| t | G2_fresh_replay | replay | 0.026 | 0.020 | 0.034 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.017 | 0.012 | 0.023 | 2000 |
| t | G3L_per_language | - | 0.111 | 0.097 | 0.125 | 2000 |
| t | G3_representative | - | 0.048 | 0.039 | 0.058 | 2000 |
| t | G4_stratified | - | 0.013 | 0.009 | 0.019 | 2000 |
| t | G4_stratified_anytime | - | 0.002 | 0.001 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.025 | 0.019 | 0.033 | 2000 |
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
| t | G0_raw_stale | cross_rendered | 0.436 | 0.193 | 0.690 | 10 | 1000 |
| t | G0_raw_stale | random | 0.836 | 0.674 | 0.961 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.260 | 0.060 | 0.520 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.612 | 0.363 | 0.844 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.641 | 0.384 | 0.873 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.606 | 0.364 | 0.832 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.306 | 0.114 | 0.546 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.676 | 0.418 | 0.909 | 10 | 1000 |
| t | G3L_per_language | - | 0.948 | 0.880 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.720 | 0.479 | 0.935 | 10 | 1000 |
| t | G4_stratified | - | 0.854 | 0.653 | 0.998 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.793 | 0.541 | 0.982 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.870 | 0.692 | 0.998 | 10 | 1000 |
| t0 | G0_raw_stale | cross_rendered | 0.350 | 0.108 | 0.603 | 12 | 1200 |
| t0 | G0_raw_stale | random | 0.871 | 0.762 | 0.965 | 12 | 1200 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.187 | 0.025 | 0.418 | 12 | 1200 |
| t0 | G1_stale_mcnemar | random | 0.565 | 0.348 | 0.789 | 12 | 1200 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t0 | G1_stale_mcnemar | replay_fixed | 0.999 | 0.998 | 1.000 | 12 | 1200 |
| t0 | G2_fresh_replay | cross_rendered | 0.187 | 0.025 | 0.418 | 12 | 1200 |
| t0 | G2_fresh_replay | random | 0.565 | 0.348 | 0.789 | 12 | 1200 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t0 | G2_fresh_replay | replay_fixed | 0.999 | 0.998 | 1.000 | 12 | 1200 |
| t0 | G3L_per_language | - | 0.995 | 0.985 | 1.000 | 12 | 1200 |
| t0 | G3_representative | - | 0.962 | 0.931 | 0.988 | 12 | 1200 |
| t0 | G4_stratified | - | 0.999 | 0.998 | 1.000 | 12 | 1200 |
| t0 | G4_stratified_anytime | - | 0.852 | 0.738 | 0.949 | 12 | 1200 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 12 | 1200 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | cross_rendered | 0.332 | 0.147 | 0.547 | 17 | 1700 |
| population | t | G0_raw_stale | random | 0.214 | 0.094 | 0.341 | 17 | 1700 |
| population | t | G0_raw_stale | replay | 0.588 | 0.353 | 0.824 | 17 | 1700 |
| population | t | G0_raw_stale | replay_fixed | 0.412 | 0.176 | 0.647 | 17 | 1700 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.435 | 0.224 | 0.669 | 17 | 1700 |
| population | t | G1_stale_mcnemar | random | 0.244 | 0.091 | 0.438 | 17 | 1700 |
| population | t | G1_stale_mcnemar | replay | 0.588 | 0.353 | 0.824 | 17 | 1700 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.412 | 0.176 | 0.647 | 17 | 1700 |
| population | t | G2_fresh_replay | cross_rendered | 0.235 | 0.095 | 0.422 | 17 | 1700 |
| population | t | G2_fresh_replay | random | 0.246 | 0.102 | 0.422 | 17 | 1700 |
| population | t | G2_fresh_replay | replay | 0.421 | 0.232 | 0.624 | 17 | 1700 |
| population | t | G2_fresh_replay | replay_fixed | 0.268 | 0.112 | 0.447 | 17 | 1700 |
| population | t | G3L_per_language | - | 0.276 | 0.102 | 0.469 | 17 | 1700 |
| population | t | G3_representative | - | 0.209 | 0.061 | 0.379 | 17 | 1700 |
| population | t | G4_stratified | - | 0.294 | 0.110 | 0.488 | 17 | 1700 |
| population | t | G4_stratified_anytime | - | 0.305 | 0.122 | 0.520 | 17 | 1700 |
| population | t | G4_stratified_fixed_alpha | - | 0.294 | 0.115 | 0.487 | 17 | 1700 |
| population | t0 | G0_raw_stale | cross_rendered | 0.433 | 0.217 | 0.656 | 18 | 1800 |
| population | t0 | G0_raw_stale | random | 0.101 | 0.032 | 0.180 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay | 0.667 | 0.444 | 0.889 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay_fixed | 0.333 | 0.111 | 0.556 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.542 | 0.325 | 0.761 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | random | 0.290 | 0.121 | 0.479 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay | 0.667 | 0.444 | 0.889 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.289 | 0.109 | 0.507 | 18 | 1800 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.542 | 0.325 | 0.761 | 18 | 1800 |
| population | t0 | G2_fresh_replay | random | 0.290 | 0.121 | 0.479 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay | 0.667 | 0.444 | 0.889 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.289 | 0.109 | 0.507 | 18 | 1800 |
| population | t0 | G3L_per_language | - | 0.133 | 0.010 | 0.303 | 18 | 1800 |
| population | t0 | G3_representative | - | 0.026 | 0.007 | 0.049 | 18 | 1800 |
| population | t0 | G4_stratified | - | 0.224 | 0.057 | 0.409 | 18 | 1800 |
| population | t0 | G4_stratified_anytime | - | 0.210 | 0.074 | 0.370 | 18 | 1800 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.245 | 0.066 | 0.444 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.626 | 0.419 | 0.827 | 17 | 1700 |
| any_language | t | G0_raw_stale | random | 0.287 | 0.136 | 0.445 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay | 0.882 | 0.706 | 1.000 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay_fixed | 0.118 | 0.000 | 0.294 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.729 | 0.529 | 0.906 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | random | 0.514 | 0.309 | 0.728 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay | 0.882 | 0.706 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.119 | 0.000 | 0.295 | 17 | 1700 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.484 | 0.281 | 0.701 | 17 | 1700 |
| any_language | t | G2_fresh_replay | random | 0.511 | 0.309 | 0.714 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay | 0.694 | 0.508 | 0.863 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.404 | 0.218 | 0.606 | 17 | 1700 |
| any_language | t | G3L_per_language | - | 0.070 | 0.016 | 0.135 | 17 | 1700 |
| any_language | t | G3_representative | - | 0.415 | 0.219 | 0.623 | 17 | 1700 |
| any_language | t | G4_stratified | - | 0.167 | 0.041 | 0.316 | 17 | 1700 |
| any_language | t | G4_stratified_anytime | - | 0.232 | 0.068 | 0.427 | 17 | 1700 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.149 | 0.031 | 0.289 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.600 | 0.381 | 0.817 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | random | 0.200 | 0.071 | 0.352 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.167 | 0.000 | 0.333 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.709 | 0.499 | 0.889 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | random | 0.447 | 0.253 | 0.644 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.124 | 0.001 | 0.290 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.709 | 0.499 | 0.889 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | random | 0.447 | 0.253 | 0.644 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.124 | 0.001 | 0.290 | 18 | 1800 |
| any_language | t0 | G3L_per_language | - | 0.007 | 0.000 | 0.017 | 18 | 1800 |
| any_language | t0 | G3_representative | - | 0.187 | 0.032 | 0.360 | 18 | 1800 |
| any_language | t0 | G4_stratified | - | 0.092 | 0.000 | 0.219 | 18 | 1800 |
| any_language | t0 | G4_stratified_anytime | - | 0.099 | 0.024 | 0.182 | 18 | 1800 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.101 | 0.000 | 0.248 | 18 | 1800 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | cross_rendered | 0.506 | 0.143 | 0.857 | 7 | 700 |
| en | t | G0_raw_stale | random | 0.231 | 0.056 | 0.439 | 7 | 700 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.630 | 0.290 | 0.914 | 7 | 700 |
| en | t | G1_stale_mcnemar | random | 0.413 | 0.131 | 0.814 | 7 | 700 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t | G2_fresh_replay | cross_rendered | 0.366 | 0.084 | 0.650 | 7 | 700 |
| en | t | G2_fresh_replay | random | 0.374 | 0.090 | 0.710 | 7 | 700 |
| en | t | G2_fresh_replay | replay | 0.640 | 0.340 | 0.910 | 7 | 700 |
| en | t | G2_fresh_replay | replay_fixed | 0.461 | 0.143 | 0.743 | 7 | 700 |
| en | t | G3L_per_language | - | 0.074 | 0.000 | 0.160 | 7 | 700 |
| en | t | G3_representative | - | 0.233 | 0.000 | 0.519 | 7 | 700 |
| en | t | G4_stratified | - | 0.209 | 0.003 | 0.429 | 7 | 700 |
| en | t | G4_stratified_anytime | - | 0.283 | 0.021 | 0.561 | 7 | 700 |
| en | t | G4_stratified_fixed_alpha | - | 0.186 | 0.003 | 0.406 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.637 | 0.303 | 0.970 | 6 | 600 |
| en | t0 | G0_raw_stale | random | 0.075 | 0.000 | 0.218 | 6 | 600 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.678 | 0.333 | 1.000 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | random | 0.263 | 0.002 | 0.590 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.678 | 0.333 | 1.000 | 6 | 600 |
| en | t0 | G2_fresh_replay | random | 0.263 | 0.002 | 0.590 | 6 | 600 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G3_representative | - | 0.002 | 0.000 | 0.005 | 6 | 600 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| en | t0 | G4_stratified_anytime | - | 0.065 | 0.000 | 0.195 | 6 | 600 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 6 | 600 |
| es | t | G0_raw_stale | cross_rendered | 0.300 | 0.000 | 0.684 | 5 | 500 |
| es | t | G0_raw_stale | random | 0.002 | 0.000 | 0.006 | 5 | 500 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.482 | 0.084 | 0.880 | 5 | 500 |
| es | t | G1_stale_mcnemar | random | 0.084 | 0.000 | 0.252 | 5 | 500 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 5 | 500 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G2_fresh_replay | cross_rendered | 0.246 | 0.000 | 0.618 | 5 | 500 |
| es | t | G2_fresh_replay | random | 0.076 | 0.000 | 0.224 | 5 | 500 |
| es | t | G2_fresh_replay | replay | 0.538 | 0.156 | 0.920 | 5 | 500 |
| es | t | G2_fresh_replay | replay_fixed | 0.126 | 0.000 | 0.378 | 5 | 500 |
| es | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G3_representative | - | 0.002 | 0.000 | 0.006 | 5 | 500 |
| es | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t | G4_stratified_anytime | - | 0.018 | 0.000 | 0.054 | 5 | 500 |
| es | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 5 | 500 |
| es | t0 | G0_raw_stale | cross_rendered | 0.407 | 0.127 | 0.709 | 7 | 700 |
| es | t0 | G0_raw_stale | random | 0.067 | 0.000 | 0.190 | 7 | 700 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.680 | 0.326 | 0.956 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | random | 0.279 | 0.039 | 0.581 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.680 | 0.326 | 0.956 | 7 | 700 |
| es | t0 | G2_fresh_replay | random | 0.279 | 0.039 | 0.581 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G3_representative | - | 0.053 | 0.011 | 0.094 | 7 | 700 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t0 | G4_stratified_anytime | - | 0.129 | 0.000 | 0.291 | 7 | 700 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | cross_rendered | 0.604 | 0.369 | 0.830 | 11 | 1100 |
| zh | t | G0_raw_stale | random | 0.198 | 0.050 | 0.359 | 11 | 1100 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.764 | 0.529 | 0.996 | 11 | 1100 |
| zh | t | G1_stale_mcnemar | random | 0.442 | 0.203 | 0.685 | 11 | 1100 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.002 | 0.000 | 0.005 | 11 | 1100 |
| zh | t | G2_fresh_replay | cross_rendered | 0.409 | 0.164 | 0.656 | 11 | 1100 |
| zh | t | G2_fresh_replay | random | 0.434 | 0.209 | 0.656 | 11 | 1100 |
| zh | t | G2_fresh_replay | replay | 0.718 | 0.509 | 0.901 | 11 | 1100 |
| zh | t | G2_fresh_replay | replay_fixed | 0.365 | 0.127 | 0.604 | 11 | 1100 |
| zh | t | G3L_per_language | - | 0.081 | 0.000 | 0.167 | 11 | 1100 |
| zh | t | G3_representative | - | 0.278 | 0.086 | 0.491 | 11 | 1100 |
| zh | t | G4_stratified | - | 0.188 | 0.005 | 0.375 | 11 | 1100 |
| zh | t | G4_stratified_anytime | - | 0.274 | 0.049 | 0.519 | 11 | 1100 |
| zh | t | G4_stratified_fixed_alpha | - | 0.160 | 0.005 | 0.331 | 11 | 1100 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.580 | 0.286 | 0.868 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.084 | 0.015 | 0.181 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.776 | 0.505 | 0.984 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.365 | 0.125 | 0.609 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.776 | 0.505 | 0.984 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.365 | 0.125 | 0.609 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.128 | 0.016 | 0.313 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.112 | 0.000 | 0.231 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G0_raw_stale | cross_rendered | 0.641 | 0.345 | 0.896 | 10 | 1000 |
| sw | t | G0_raw_stale | random | 0.305 | 0.117 | 0.527 | 10 | 1000 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.741 | 0.481 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | random | 0.555 | 0.290 | 0.810 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | cross_rendered | 0.492 | 0.223 | 0.746 | 10 | 1000 |
| sw | t | G2_fresh_replay | random | 0.545 | 0.286 | 0.779 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay | 0.700 | 0.464 | 0.898 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay_fixed | 0.340 | 0.116 | 0.588 | 10 | 1000 |
| sw | t | G3L_per_language | - | 0.028 | 0.000 | 0.084 | 10 | 1000 |
| sw | t | G3_representative | - | 0.411 | 0.130 | 0.682 | 10 | 1000 |
| sw | t | G4_stratified | - | 0.056 | 0.000 | 0.166 | 10 | 1000 |
| sw | t | G4_stratified_anytime | - | 0.114 | 0.009 | 0.300 | 10 | 1000 |
| sw | t | G4_stratified_fixed_alpha | - | 0.046 | 0.000 | 0.136 | 10 | 1000 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.548 | 0.221 | 0.874 | 9 | 900 |
| sw | t0 | G0_raw_stale | random | 0.230 | 0.009 | 0.516 | 9 | 900 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.751 | 0.460 | 0.982 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | random | 0.421 | 0.140 | 0.717 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.751 | 0.460 | 0.982 | 9 | 900 |
| sw | t0 | G2_fresh_replay | random | 0.421 | 0.140 | 0.717 | 9 | 900 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G3_representative | - | 0.363 | 0.073 | 0.668 | 9 | 900 |
| sw | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G4_stratified_anytime | - | 0.057 | 0.000 | 0.170 | 9 | 900 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.087 | 0.630 | 0.322 | 0.754 | False | 0.621 | 0.324 |
| t | qwen3-8b | qwen3-8b-q8 | 0.084 | 0.662 | 0.322 | 0.754 | False | 0.659 | 0.326 |
| t | qwen3-8b | qwen3-8b-q4 | 0.071 | 0.739 | 0.269 | 0.679 | False | 0.739 | 0.256 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.093 | 0.823 | 0.211 | 0.864 | False | 0.821 | 0.213 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.098 | 0.551 | 0.110 | 0.759 | False | 0.553 | 0.111 |
| t | qwen3-8b | llama31-8b-bf16 | 0.190 | 0.600 | 0.261 | 0.813 | False | 0.599 | 0.273 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.056 | 0.731 | 0.136 | 0.817 | False | 0.732 | 0.137 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.098 | 0.551 | 0.135 | 0.759 | False | 0.546 | 0.138 |
| t | gemma3-12b | gemma3-12b-q8 | 0.091 | 0.615 | 0.141 | 0.825 | False | 0.617 | 0.140 |
| t | gemma3-12b | gemma3-12b-q4 | 0.130 | 0.687 | 0.163 | 0.840 | False | 0.679 | 0.157 |
| t | gemma3-12b | gemma3-12b-qat | 0.113 | 0.617 | 0.165 | 0.861 | False | 0.611 | 0.157 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.217 | 0.697 | 0.333 | 0.864 | False | 0.698 | 0.324 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.087 | 0.630 | 0.193 | 0.754 | False | 0.633 | 0.198 |
| t | gemma3-12b | llama31-8b-bf16 | 0.190 | 0.600 | 0.299 | 0.813 | False | 0.604 | 0.301 |
| t | llama31-8b | llama31-8b-bf16 | 0.190 | 0.600 | 0.198 | 0.813 | False | 0.606 | 0.193 |
| t | llama31-8b | llama31-8b-q8 | 0.175 | 0.586 | 0.222 | 0.804 | False | 0.583 | 0.222 |
| t | llama31-8b | llama31-8b-q4 | 0.210 | 0.683 | 0.254 | 0.782 | False | 0.683 | 0.257 |
| t | llama31-8b | llama32-3b-bf16 | 0.295 | 0.658 | 0.489 | 0.840 | False | 0.659 | 0.479 |
| t | llama31-8b | qwen3-8b-bf16 | 0.087 | 0.630 | 0.111 | 0.754 | False | 0.625 | 0.110 |
| t | llama31-8b | gemma3-12b-bf16 | 0.098 | 0.551 | 0.070 | 0.759 | False | 0.548 | 0.068 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.056 | 0.731 | 0.138 | 0.817 | False | 0.734 | 0.137 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.056 | 0.667 | 0.166 | 0.774 | False | 0.666 | 0.169 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.087 | 0.630 | 0.248 | 0.754 | False | 0.629 | 0.248 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.068 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.064 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.071 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.084 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.095 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.049 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.095 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.089 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.144 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.111 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.184 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.068 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.184 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.193 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.260 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.068 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.095 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.049 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.063 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.068 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.155 | 0.132 | 0.182 | 799 | 0.028 | 0.024 | 0.033 | 4814 | 0.506 | 257.504 |
| t | G2_fresh_replay | replay_fixed | 0.146 | 0.124 | 0.173 | 799 | 0.025 | 0.021 | 0.030 | 4814 | 0.817 | 268.537 |
| t | G3L_per_language | - | 0.404 | 0.371 | 0.439 | 799 | 0.092 | 0.085 | 0.101 | 4814 | 0.984 | 4000.000 |
| t | G3_representative | - | 0.220 | 0.193 | 0.250 | 799 | 0.040 | 0.035 | 0.046 | 4814 | 0.911 | 4000.000 |
| t | G4_stratified | - | 0.004 | 0.001 | 0.011 | 799 | 0.001 | 0.000 | 0.002 | 4814 | 0.882 | 4127.540 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4814 | 0.773 | 3109.889 |
| t | G4_stratified_fixed_alpha | - | 0.126 | 0.105 | 0.151 | 799 | 0.022 | 0.018 | 0.027 | 4814 | 0.966 | 4110.992 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.280 | 202.827 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.944 | 167.848 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.998 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.948 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.916 | 4073.351 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.625 | 3044.008 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4922 | 0.998 | 4061.629 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 49.977 | 0.076 | 0.117 | 0.471 | 0.988 | 15 |
| t | replay | 100 | 79.832 | 0.058 | 0.110 | 0.422 | 0.933 | 15 |
| t | replay | 200 | 89.216 | 0.056 | 0.108 | 0.428 | 0.941 | 15 |
| t | replay | 400 | 102.477 | 0.052 | 0.111 | 0.406 | 0.931 | 15 |
| t | replay | 800 | 125.360 | 0.047 | 0.110 | 0.393 | 0.910 | 15 |
| t | replay | 1600 | 142.644 | 0.043 | 0.109 | 0.385 | 0.916 | 15 |
| t | replay_fixed | 50 | 49.582 | 0.074 | 0.140 | 0.283 | 1.000 | 15 |
| t | replay_fixed | 100 | 79.861 | 0.062 | 0.137 | 0.279 | 0.971 | 15 |
| t | replay_fixed | 200 | 100.392 | 0.057 | 0.137 | 0.262 | 0.983 | 15 |
| t | replay_fixed | 400 | 111.017 | 0.054 | 0.141 | 0.302 | 1.000 | 15 |
| t | replay_fixed | 800 | 133.809 | 0.050 | 0.144 | 0.314 | 0.955 | 15 |
| t | replay_fixed | 1600 | 151.194 | 0.048 | 0.151 | 0.336 | 0.973 | 15 |
| t0 | replay | 50 | 49.629 | 0.046 | 0.360 | 0.667 | 1.000 | 15 |
| t0 | replay | 100 | 70.360 | 0.035 | 0.361 | 0.667 | 1.000 | 15 |
| t0 | replay | 200 | 72.840 | 0.035 | 0.359 | 0.667 | 1.000 | 15 |
| t0 | replay | 400 | 85.670 | 0.029 | 0.351 | 0.667 | 1.000 | 15 |
| t0 | replay | 800 | 100.799 | 0.022 | 0.344 | 0.667 | 1.000 | 15 |
| t0 | replay | 1600 | 108.522 | 0.016 | 0.339 | 0.667 | 1.000 | 15 |
| t0 | replay_fixed | 50 | 48.172 | 0.057 | 0.374 | 0.283 | 1.000 | 15 |
| t0 | replay_fixed | 100 | 69.331 | 0.050 | 0.373 | 0.292 |  | 15 |
| t0 | replay_fixed | 200 | 76.404 | 0.048 | 0.374 | 0.290 |  | 15 |
| t0 | replay_fixed | 400 | 85.928 | 0.042 | 0.378 | 0.311 |  | 15 |
| t0 | replay_fixed | 800 | 100.301 | 0.036 | 0.381 | 0.319 |  | 15 |
| t0 | replay_fixed | 1600 | 108.583 | 0.031 | 0.383 | 0.331 |  | 15 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.427 | 0.008 | 0.846 | 4 | 300 | 0.175 |
| t | 0.500 | G2_fresh_replay | sw | 0.398 | 0.144 | 0.683 | 8 | 600 | 0.175 |
| t | 0.500 | G2_fresh_replay | zh | 0.584 | 0.333 | 0.832 | 10 | 660 | 0.175 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.175 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.037 | 0.000 | 0.112 | 8 | 600 | 0.175 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.143 | 0.030 | 0.292 | 10 | 660 | 0.175 |
| t | 0.700 | G2_fresh_replay | es | 0.433 | 0.000 | 0.867 | 4 | 300 | 0.192 |
| t | 0.700 | G2_fresh_replay | sw | 0.417 | 0.150 | 0.702 | 8 | 600 | 0.192 |
| t | 0.700 | G2_fresh_replay | zh | 0.610 | 0.347 | 0.855 | 10 | 660 | 0.192 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.192 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.037 | 0.000 | 0.112 | 8 | 600 | 0.192 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.162 | 0.030 | 0.338 | 10 | 660 | 0.192 |
| t | 0.900 | G2_fresh_replay | es | 0.500 | 0.117 | 0.883 | 4 | 300 | 0.289 |
| t | 0.900 | G2_fresh_replay | sw | 0.546 | 0.321 | 0.773 | 8 | 600 | 0.289 |
| t | 0.900 | G2_fresh_replay | zh | 0.685 | 0.462 | 0.887 | 10 | 660 | 0.289 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.289 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.069 | 0.000 | 0.202 | 8 | 600 | 0.289 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.190 | 0.053 | 0.402 | 10 | 660 | 0.289 |
| t | 0.970 | G2_fresh_replay | es | 0.688 | 0.371 | 0.925 | 4 | 300 | 0.506 |
| t | 0.970 | G2_fresh_replay | sw | 0.781 | 0.600 | 0.929 | 8 | 600 | 0.506 |
| t | 0.970 | G2_fresh_replay | zh | 0.842 | 0.680 | 0.962 | 10 | 660 | 0.506 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 4 | 300 | 0.506 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.058 | 0.000 | 0.171 | 8 | 600 | 0.506 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.192 | 0.045 | 0.398 | 10 | 660 | 0.506 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.117 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.117 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.117 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.117 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.117 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.117 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.123 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.123 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.123 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.123 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.123 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.123 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.180 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.180 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.180 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 7 | 420 | 0.180 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.180 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.180 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 7 | 420 | 0.349 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.349 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.349 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.005 | 0.000 | 0.014 | 7 | 420 | 0.349 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.349 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.004 | 0.000 | 0.011 | 9 | 600 | 0.349 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.317 | 0.008 | 0.650 | 6 | 280 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | es | 0.025 | 0.000 | 0.075 | 4 | 200 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | sw | 0.419 | 0.131 | 0.713 | 8 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | zh | 0.415 | 0.180 | 0.670 | 10 | 440 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 2000 |  | en | 0.271 | 0.000 | 0.604 | 6 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | sw | 0.340 | 0.083 | 0.621 | 8 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | zh | 0.300 | 0.092 | 0.535 | 10 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 4000 |  | en | 0.250 | 0.000 | 0.583 | 6 | 280 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | sw | 0.315 | 0.083 | 0.600 | 8 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | zh | 0.247 | 0.050 | 0.480 | 10 | 440 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | en | 0.208 | 0.000 | 0.542 | 6 | 280 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | sw | 0.255 | 0.047 | 0.542 | 8 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | zh | 0.152 | 0.000 | 0.345 | 10 | 440 | 0.062 | 0.034 | 0.111 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.337 | 0.037 | 0.654 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.019 | 0.000 | 0.056 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.198 | 0.047 | 0.386 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.285 | 0.085 | 0.538 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.367 | 0.050 | 0.683 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.136 | 0.008 | 0.318 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.297 | 0.072 | 0.565 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.358 | 0.050 | 0.675 | 6 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.135 | 0.001 | 0.329 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.283 | 0.077 | 0.528 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.254 | 0.004 | 0.571 | 6 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.075 | 0.006 | 0.200 | 8 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.198 | 0.050 | 0.415 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.275 | 0.000 | 0.558 | 6 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.081 | 0.000 | 0.244 | 8 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.237 | 0.065 | 0.492 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.246 | 0.021 | 0.479 | 6 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.087 | 0.000 | 0.231 | 8 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.210 | 0.057 | 0.410 | 10 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.188 | 0.000 | 0.454 | 6 | 280 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.016 | 0.000 | 0.047 | 8 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.128 | 0.013 | 0.305 | 10 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.133 | 0.000 | 0.267 | 6 | 280 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.031 | 0.000 | 0.094 | 8 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.130 | 0.025 | 0.285 | 10 | 440 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.092 | 0.000 | 0.217 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.025 | 0.000 | 0.075 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.102 | 0.020 | 0.212 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.117 | 0.000 | 0.325 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.003 | 0.000 | 0.009 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.080 | 0.003 | 0.223 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.033 | 0.000 | 0.100 | 6 | 280 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.006 | 0.000 | 0.019 | 8 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.028 | 0.000 | 0.073 | 10 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.013 | 0.000 | 0.029 | 6 | 280 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 4 | 200 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.015 | 0.000 | 0.035 | 10 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.035 | 0.000 | 0.105 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.225 | 0.071 | 0.382 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.377 | 0.120 | 0.642 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.311 | 0.133 | 0.514 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.005 | 0.000 | 0.015 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.079 | 0.014 | 0.143 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.289 | 0.061 | 0.546 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.161 | 0.028 | 0.361 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.011 | 0.004 | 0.018 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.225 | 0.007 | 0.468 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.103 | 0.003 | 0.292 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.202 | 0.000 | 0.417 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.083 | 0.000 | 0.250 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.039 | 0.000 | 0.117 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.017 | 0.000 | 0.050 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 5 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.174 | 0.163 | 0.127 | 0.095 |
| es | 0.102 | 0.147 | 0.073 | 0.059 |
| sw | 0.240 | 0.340 | 0.447 | 0.242 |
| zh | 0.245 | 0.330 | 0.165 | 0.248 |

## Language transfer: t_cross_rendered

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.167 | 0.510 | 0.322 | 0.273 |
| es | 0.167 | 0.167 | 0.122 | 0.171 |
| sw | 0.481 | 0.723 | 0.470 | 0.532 |
| zh | 0.386 | 0.410 | 0.467 | 0.255 |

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
| en | 0.000 | 0.143 | 0.111 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.100 |
| sw | 0.167 | 0.714 | 0.000 | 0.600 |
| zh | 0.000 | 0.286 | 0.111 | 0.000 |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.661 | 0.606 |
| model_swap | 0.883 | 1.000 | 0.406 |
| quantization | 0.671 | 0.539 | 0.783 |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.667 | 0.378 |
| model_swap | 0.794 | 1.000 | 0.417 |
| quantization | 0.767 | 0.661 | 0.642 |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.467 | 0.461 |
| model_swap | 0.633 | 0.892 | 0.117 |
| quantization | 0.504 | 0.206 | 0.483 |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.828 | 0.507 |
| model_swap | 1.000 | 1.000 | 0.350 |
| quantization | 0.787 | 0.289 | 0.333 |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 0.672 | 0.387 |
| model_swap | 0.944 | 0.983 | 0.383 |
| quantization | 0.812 | 0.689 | 0.494 |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization |
|---|---|---|---|
| model_size |  | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.621 |
| quantization | 0.792 | 0.217 | 0.333 |
