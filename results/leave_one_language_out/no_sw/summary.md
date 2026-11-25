# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.003 | 0.001 | -0.008 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.043 | -0.053 | 0.022 | -0.003 | -0.032 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.017 | -0.020 | -0.034 | 0.006 | 0.048 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.166 | 0.187 | 0.096 | 0.091 | -0.004 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.073 | 0.069 | 0.103 | 0.062 | 0.099 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.086 | 0.083 | 0.053 | 0.153 | 0.116 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.022 | -0.027 | -0.016 | 0.027 | -0.003 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.058 | -0.066 | -0.023 | 0.001 | -0.035 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.004 | 0.001 | 0.007 | -0.002 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.002 | 0.006 | -0.011 | -0.018 | -0.026 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.018 | -0.026 | 0.007 | 0.020 | 0.035 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.129 | 0.140 | 0.075 | 0.134 | 0.011 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.076 | 0.087 | 0.021 | 0.063 | -0.016 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.073 | -0.069 | -0.103 | -0.062 | -0.099 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.014 | 0.014 | -0.050 | 0.091 | 0.017 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.006 | 0.006 | 0.001 | 0.014 | -0.007 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.007 | 0.002 | 0.016 | 0.063 | -0.009 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.132 | 0.109 | 0.235 | 0.251 | 0.215 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.040 | 0.046 | 0.022 | 0.014 | 0.006 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.086 | -0.083 | -0.053 | -0.153 | -0.116 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.014 | -0.014 | 0.050 | -0.091 | -0.017 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.042 | 0.044 | 0.033 | 0.036 | 0.043 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.022 | 0.027 | 0.016 | -0.027 | 0.003 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.001 | 0.000 | 0.003 | -0.003 | -0.025 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.043 | -0.052 | 0.028 | -0.007 | -0.035 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.015 | -0.020 | -0.030 | 0.010 | 0.075 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.179 | 0.200 | 0.122 | 0.090 | 0.013 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.078 | 0.072 | 0.105 | 0.090 | 0.113 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.086 | 0.090 | 0.007 | 0.147 | 0.082 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.008 | 0.007 | -0.013 | 0.028 | 0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.043 | -0.050 | -0.025 | -0.005 | -0.003 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.005 | 0.005 | -0.013 | -0.007 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.005 | 0.010 | -0.007 | -0.037 | -0.013 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.018 | -0.025 | 0.013 | -0.005 | 0.030 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.140 | 0.155 | 0.072 | 0.105 | 0.028 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.082 | 0.095 | 0.025 | 0.035 | -0.003 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.078 | -0.072 | -0.105 | -0.090 | -0.113 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.009 | 0.018 | -0.098 | 0.058 | -0.030 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.009 | -0.013 | 0.010 | 0.000 | -0.003 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.016 | 0.013 | 0.033 | 0.045 | 0.020 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.115 | 0.098 | 0.233 | 0.145 | 0.195 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.051 | 0.055 | 0.048 | 0.013 | 0.048 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.086 | -0.090 | -0.007 | -0.147 | -0.082 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.009 | -0.018 | 0.098 | -0.058 | 0.030 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.002 | -0.005 | 0.028 | 0.028 | 0.055 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.008 | -0.007 | 0.013 | -0.028 | -0.020 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.346 | 0.325 | 0.367 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.001 | 0.000 | 0.003 | 2000 |
| t | G0_raw_stale | random | 0.297 | 0.278 | 0.318 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.040 | 0.032 | 0.049 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.043 | 0.035 | 0.052 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.977 | 0.969 | 0.982 | 2000 |
| t | G2_fresh_replay | amplified | 0.026 | 0.020 | 0.034 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.041 | 0.033 | 0.050 | 2000 |
| t | G2_fresh_replay | random | 0.031 | 0.024 | 0.040 | 2000 |
| t | G2_fresh_replay | replay | 0.034 | 0.026 | 0.042 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.026 | 0.020 | 0.034 | 2000 |
| t | G3L_per_language | - | 0.118 | 0.105 | 0.133 | 2000 |
| t | G3_representative | - | 0.043 | 0.035 | 0.052 | 2000 |
| t | G4_stratified | - | 0.015 | 0.010 | 0.021 | 2000 |
| t | G4_stratified_anytime | - | 0.002 | 0.001 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.028 | 0.022 | 0.036 | 2000 |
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
| t | G0_raw_stale | amplified | 0.895 | 0.733 | 1.000 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.489 | 0.208 | 0.758 | 10 | 1000 |
| t | G0_raw_stale | random | 0.904 | 0.798 | 0.985 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.731 | 0.482 | 0.941 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.305 | 0.067 | 0.547 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.686 | 0.466 | 0.898 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.759 | 0.521 | 0.946 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.651 | 0.371 | 0.900 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.704 | 0.484 | 0.903 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.295 | 0.083 | 0.537 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.882 | 0.786 | 0.959 | 10 | 1000 |
| t | G3L_per_language | - | 0.995 | 0.985 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.903 | 0.713 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.972 | 0.924 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.885 | 0.763 | 0.979 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.983 | 0.951 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.975 | 0.925 | 1.000 | 8 | 800 |
| t0 | G0_raw_stale | cross_rendered | 0.566 | 0.255 | 0.877 | 8 | 800 |
| t0 | G0_raw_stale | random | 0.954 | 0.864 | 1.000 | 8 | 800 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 8 | 800 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G1_stale_mcnemar | amplified | 0.849 | 0.624 | 0.985 | 8 | 800 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.453 | 0.128 | 0.767 | 8 | 800 |
| t0 | G1_stale_mcnemar | random | 0.845 | 0.612 | 0.998 | 8 | 800 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 8 | 800 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G2_fresh_replay | amplified | 0.849 | 0.624 | 0.985 | 8 | 800 |
| t0 | G2_fresh_replay | cross_rendered | 0.453 | 0.128 | 0.767 | 8 | 800 |
| t0 | G2_fresh_replay | random | 0.845 | 0.612 | 0.998 | 8 | 800 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 8 | 800 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G3L_per_language | - | 0.971 | 0.914 | 1.000 | 8 | 800 |
| t0 | G3_representative | - | 0.949 | 0.846 | 1.000 | 8 | 800 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G4_stratified_anytime | - | 0.880 | 0.655 | 1.000 | 8 | 800 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 8 | 800 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.086 | 0.013 | 0.193 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.286 | 0.110 | 0.491 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.072 | 0.021 | 0.138 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.149 | 0.018 | 0.310 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.386 | 0.190 | 0.604 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.175 | 0.049 | 0.328 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.443 | 0.221 | 0.665 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.134 | 0.019 | 0.285 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.201 | 0.046 | 0.383 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.167 | 0.048 | 0.313 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.392 | 0.193 | 0.616 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.102 | 0.043 | 0.173 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.172 | 0.052 | 0.303 | 18 | 1800 |
| population | t | G3_representative | - | 0.056 | 0.000 | 0.165 | 18 | 1800 |
| population | t | G4_stratified | - | 0.074 | 0.022 | 0.136 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.081 | 0.026 | 0.156 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.086 | 0.028 | 0.153 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.062 | 0.016 | 0.116 | 18 | 1800 |
| population | t0 | G0_raw_stale | cross_rendered | 0.193 | 0.054 | 0.384 | 18 | 1800 |
| population | t0 | G0_raw_stale | random | 0.050 | 0.010 | 0.097 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay_fixed | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | amplified | 0.067 | 0.000 | 0.171 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.243 | 0.072 | 0.449 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | random | 0.069 | 0.001 | 0.174 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.465 | 0.243 | 0.687 | 18 | 1800 |
| population | t0 | G2_fresh_replay | amplified | 0.067 | 0.000 | 0.171 | 18 | 1800 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.243 | 0.072 | 0.449 | 18 | 1800 |
| population | t0 | G2_fresh_replay | random | 0.069 | 0.001 | 0.174 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.465 | 0.243 | 0.687 | 18 | 1800 |
| population | t0 | G3L_per_language | - | 0.190 | 0.066 | 0.341 | 18 | 1800 |
| population | t0 | G3_representative | - | 0.024 | 0.000 | 0.069 | 18 | 1800 |
| population | t0 | G4_stratified | - | 0.415 | 0.193 | 0.633 | 18 | 1800 |
| population | t0 | G4_stratified_anytime | - | 0.107 | 0.009 | 0.232 | 18 | 1800 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.436 | 0.217 | 0.657 | 18 | 1800 |
| any_language | t | G0_raw_stale | amplified | 0.347 | 0.154 | 0.549 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.616 | 0.394 | 0.829 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.359 | 0.168 | 0.556 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 0.889 | 0.722 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.111 | 0.000 | 0.278 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | amplified | 0.482 | 0.272 | 0.699 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.719 | 0.524 | 0.893 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.507 | 0.304 | 0.714 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 0.889 | 0.722 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.112 | 0.000 | 0.278 | 18 | 1800 |
| any_language | t | G2_fresh_replay | amplified | 0.463 | 0.254 | 0.679 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.497 | 0.292 | 0.713 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.494 | 0.292 | 0.703 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.724 | 0.535 | 0.900 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.352 | 0.179 | 0.538 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.118 | 0.033 | 0.221 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.383 | 0.164 | 0.604 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.252 | 0.101 | 0.423 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.356 | 0.171 | 0.548 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.225 | 0.086 | 0.386 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | amplified | 0.269 | 0.101 | 0.458 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.582 | 0.359 | 0.802 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | random | 0.329 | 0.153 | 0.516 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.167 | 0.000 | 0.333 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.425 | 0.219 | 0.647 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.632 | 0.411 | 0.843 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | random | 0.451 | 0.233 | 0.673 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.197 | 0.053 | 0.382 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | amplified | 0.425 | 0.219 | 0.647 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.632 | 0.411 | 0.843 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | random | 0.451 | 0.233 | 0.673 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.197 | 0.053 | 0.382 | 18 | 1800 |
| any_language | t0 | G3L_per_language | - | 0.130 | 0.048 | 0.224 | 18 | 1800 |
| any_language | t0 | G3_representative | - | 0.388 | 0.182 | 0.601 | 18 | 1800 |
| any_language | t0 | G4_stratified | - | 0.189 | 0.052 | 0.364 | 18 | 1800 |
| any_language | t0 | G4_stratified_anytime | - | 0.378 | 0.175 | 0.583 | 18 | 1800 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.195 | 0.046 | 0.370 | 18 | 1800 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.028 | 0.000 | 0.079 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.457 | 0.170 | 0.741 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.051 | 0.000 | 0.103 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.188 | 0.017 | 0.400 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.661 | 0.400 | 0.887 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.249 | 0.053 | 0.457 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.157 | 0.021 | 0.336 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.277 | 0.010 | 0.543 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.220 | 0.051 | 0.400 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.672 | 0.420 | 0.897 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.108 | 0.027 | 0.202 | 9 | 900 |
| en | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G3_representative | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G4_stratified | - | 0.004 | 0.000 | 0.011 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.066 | 0.000 | 0.130 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.353 | 0.070 | 0.706 | 7 | 700 |
| en | t0 | G0_raw_stale | random | 0.001 | 0.000 | 0.004 | 7 | 700 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | amplified | 0.044 | 0.000 | 0.106 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.483 | 0.169 | 0.854 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | random | 0.044 | 0.001 | 0.127 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | amplified | 0.044 | 0.000 | 0.106 | 7 | 700 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.483 | 0.169 | 0.854 | 7 | 700 |
| en | t0 | G2_fresh_replay | random | 0.044 | 0.001 | 0.127 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified_anytime | - | 0.009 | 0.000 | 0.026 | 7 | 700 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G0_raw_stale | amplified | 0.187 | 0.000 | 0.455 | 10 | 1000 |
| es | t | G0_raw_stale | cross_rendered | 0.511 | 0.242 | 0.776 | 10 | 1000 |
| es | t | G0_raw_stale | random | 0.208 | 0.020 | 0.449 | 10 | 1000 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | amplified | 0.281 | 0.058 | 0.525 | 10 | 1000 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.695 | 0.446 | 0.903 | 10 | 1000 |
| es | t | G1_stale_mcnemar | random | 0.352 | 0.118 | 0.589 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| es | t | G2_fresh_replay | amplified | 0.264 | 0.054 | 0.517 | 10 | 1000 |
| es | t | G2_fresh_replay | cross_rendered | 0.346 | 0.097 | 0.617 | 10 | 1000 |
| es | t | G2_fresh_replay | random | 0.328 | 0.113 | 0.565 | 10 | 1000 |
| es | t | G2_fresh_replay | replay | 0.705 | 0.456 | 0.926 | 10 | 1000 |
| es | t | G2_fresh_replay | replay_fixed | 0.278 | 0.084 | 0.510 | 10 | 1000 |
| es | t | G3L_per_language | - | 0.108 | 0.000 | 0.261 | 10 | 1000 |
| es | t | G3_representative | - | 0.198 | 0.000 | 0.488 | 10 | 1000 |
| es | t | G4_stratified | - | 0.177 | 0.000 | 0.432 | 10 | 1000 |
| es | t | G4_stratified_anytime | - | 0.228 | 0.028 | 0.479 | 10 | 1000 |
| es | t | G4_stratified_fixed_alpha | - | 0.166 | 0.001 | 0.404 | 10 | 1000 |
| es | t0 | G0_raw_stale | amplified | 0.187 | 0.003 | 0.407 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.598 | 0.298 | 0.898 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.278 | 0.068 | 0.516 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.372 | 0.126 | 0.641 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.639 | 0.348 | 0.909 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.422 | 0.132 | 0.712 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.059 | 0.000 | 0.177 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.372 | 0.126 | 0.641 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.639 | 0.348 | 0.909 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.422 | 0.132 | 0.712 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.059 | 0.000 | 0.177 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.108 | 0.004 | 0.240 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.334 | 0.093 | 0.620 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.095 | 0.000 | 0.284 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.314 | 0.090 | 0.585 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.083 | 0.000 | 0.249 | 10 | 1000 |
| zh | t | G0_raw_stale | amplified | 0.248 | 0.066 | 0.496 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.511 | 0.244 | 0.780 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.241 | 0.050 | 0.480 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.322 | 0.099 | 0.610 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.695 | 0.446 | 0.923 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.372 | 0.117 | 0.633 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.319 | 0.094 | 0.600 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.341 | 0.100 | 0.618 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.375 | 0.124 | 0.645 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.716 | 0.464 | 0.944 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.287 | 0.093 | 0.513 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.066 | 0.004 | 0.181 | 10 | 1000 |
| zh | t | G3_representative | - | 0.291 | 0.093 | 0.582 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.144 | 0.023 | 0.329 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.225 | 0.056 | 0.450 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.119 | 0.016 | 0.284 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.158 | 0.020 | 0.372 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.547 | 0.249 | 0.843 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.223 | 0.065 | 0.410 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.353 | 0.112 | 0.614 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.638 | 0.355 | 0.907 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.383 | 0.098 | 0.671 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.353 | 0.112 | 0.614 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.638 | 0.355 | 0.907 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.383 | 0.098 | 0.671 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.105 | 0.020 | 0.204 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.298 | 0.082 | 0.555 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.007 | 0.000 | 0.019 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.371 | 0.094 | 0.652 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.002 | 0.000 | 0.006 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.277 | 0.000 | 0.622 | 6 | 600 |
| hi | t | G0_raw_stale | cross_rendered | 0.565 | 0.207 | 0.888 | 6 | 600 |
| hi | t | G0_raw_stale | random | 0.327 | 0.017 | 0.673 | 6 | 600 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | amplified | 0.355 | 0.022 | 0.707 | 6 | 600 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.738 | 0.405 | 0.993 | 6 | 600 |
| hi | t | G1_stale_mcnemar | random | 0.468 | 0.147 | 0.833 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G2_fresh_replay | amplified | 0.348 | 0.015 | 0.693 | 6 | 600 |
| hi | t | G2_fresh_replay | cross_rendered | 0.323 | 0.005 | 0.667 | 6 | 600 |
| hi | t | G2_fresh_replay | random | 0.453 | 0.130 | 0.833 | 6 | 600 |
| hi | t | G2_fresh_replay | replay | 0.697 | 0.375 | 0.930 | 6 | 600 |
| hi | t | G2_fresh_replay | replay_fixed | 0.385 | 0.148 | 0.640 | 6 | 600 |
| hi | t | G3L_per_language | - | 0.063 | 0.000 | 0.140 | 6 | 600 |
| hi | t | G3_representative | - | 0.333 | 0.000 | 0.667 | 6 | 600 |
| hi | t | G4_stratified | - | 0.217 | 0.000 | 0.473 | 6 | 600 |
| hi | t | G4_stratified_anytime | - | 0.323 | 0.023 | 0.647 | 6 | 600 |
| hi | t | G4_stratified_fixed_alpha | - | 0.203 | 0.002 | 0.460 | 6 | 600 |
| hi | t0 | G0_raw_stale | amplified | 0.253 | 0.003 | 0.506 | 9 | 900 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.610 | 0.330 | 0.889 | 9 | 900 |
| hi | t0 | G0_raw_stale | random | 0.372 | 0.108 | 0.650 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.403 | 0.124 | 0.723 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.709 | 0.410 | 0.997 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | random | 0.476 | 0.176 | 0.778 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | amplified | 0.403 | 0.124 | 0.723 | 9 | 900 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.709 | 0.410 | 0.997 | 9 | 900 |
| hi | t0 | G2_fresh_replay | random | 0.476 | 0.176 | 0.778 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G3L_per_language | - | 0.089 | 0.013 | 0.201 | 9 | 900 |
| hi | t0 | G3_representative | - | 0.437 | 0.111 | 0.770 | 9 | 900 |
| hi | t0 | G4_stratified | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| hi | t0 | G4_stratified_anytime | - | 0.332 | 0.099 | 0.608 | 9 | 900 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.113 | 0.504 | 0.289 | 0.729 | False | 0.498 | 0.291 |
| t | qwen3-8b | qwen3-8b-q8 | 0.117 | 0.548 | 0.286 | 0.784 | False | 0.551 | 0.269 |
| t | qwen3-8b | qwen3-8b-q4 | 0.058 | 0.354 | 0.202 | 0.535 | False | 0.359 | 0.202 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.082 | 0.527 | 0.196 | 0.737 | False | 0.522 | 0.189 |
| t | qwen3-8b | qwen3-8b-k2 | 0.265 | 0.875 | 0.144 | 0.950 | False | 0.875 | 0.144 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.183 | 0.773 | 0.277 | 0.844 | False | 0.770 | 0.268 |
| t | qwen3-8b | llama31-8b-bf16 | 0.183 | 0.524 | 0.362 | 0.717 | False | 0.528 | 0.368 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.081 | 0.454 | 0.198 | 0.673 | False | 0.447 | 0.190 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.041 | 0.302 | 0.135 | 0.529 | False | 0.289 | 0.145 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.183 | 0.773 | 0.179 | 0.844 | False | 0.771 | 0.177 |
| t | gemma3-12b | gemma3-12b-q8 | 0.183 | 0.721 | 0.178 | 0.829 | False | 0.720 | 0.179 |
| t | gemma3-12b | gemma3-12b-q4 | 0.184 | 0.726 | 0.168 | 0.834 | False | 0.723 | 0.169 |
| t | gemma3-12b | gemma3-12b-qat | 0.161 | 0.719 | 0.164 | 0.795 | False | 0.724 | 0.164 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.304 | 0.841 | 0.223 | 0.940 | False | 0.843 | 0.218 |
| t | gemma3-12b | gemma3-12b-k2 | 0.261 | 0.903 | 0.109 | 0.946 | False | 0.904 | 0.107 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.113 | 0.504 | 0.141 | 0.729 | False | 0.503 | 0.139 |
| t | gemma3-12b | llama31-8b-bf16 | 0.183 | 0.524 | 0.272 | 0.717 | False | 0.526 | 0.281 |
| t | llama31-8b | llama31-8b-bf16 | 0.183 | 0.524 | 0.204 | 0.717 | False | 0.524 | 0.204 |
| t | llama31-8b | llama31-8b-q8 | 0.188 | 0.529 | 0.236 | 0.676 | False | 0.525 | 0.232 |
| t | llama31-8b | llama31-8b-q4 | 0.179 | 0.527 | 0.233 | 0.700 | False | 0.532 | 0.233 |
| t | llama31-8b | llama32-3b-bf16 | 0.333 | 0.688 | 0.537 | 0.803 | False | 0.685 | 0.541 |
| t | llama31-8b | llama31-8b-k2 | 0.226 | 0.733 | 0.178 | 0.859 | False | 0.733 | 0.175 |
| t | llama31-8b | qwen3-8b-bf16 | 0.113 | 0.504 | 0.095 | 0.729 | False | 0.505 | 0.093 |
| t | llama31-8b | gemma3-12b-bf16 | 0.183 | 0.773 | 0.110 | 0.844 | False | 0.771 | 0.112 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.081 | 0.454 | 0.190 | 0.673 | False | 0.454 | 0.188 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.114 | 0.549 | 0.274 | 0.719 | False | 0.554 | 0.270 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.113 | 0.504 | 0.216 | 0.729 | False | 0.504 | 0.214 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.091 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.090 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.048 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.076 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.270 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.177 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.047 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.173 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.150 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.309 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.250 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.091 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.177 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.177 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.194 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.293 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.229 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.091 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.100 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.091 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.209 | 0.182 | 0.238 | 800 | 0.038 | 0.033 | 0.044 | 4792 | 0.653 | 454.534 |
| t | G2_fresh_replay | replay_fixed | 0.186 | 0.161 | 0.215 | 800 | 0.033 | 0.029 | 0.039 | 4792 | 0.868 | 437.875 |
| t | G3L_per_language | - | 0.486 | 0.452 | 0.521 | 800 | 0.104 | 0.096 | 0.113 | 4792 | 0.995 | 4000.000 |
| t | G3_representative | - | 0.220 | 0.193 | 0.250 | 800 | 0.041 | 0.036 | 0.047 | 4792 | 0.973 | 4000.000 |
| t | G4_stratified | - | 0.007 | 0.003 | 0.016 | 800 | 0.001 | 0.001 | 0.003 | 4792 | 0.888 | 4202.070 |
| t | G4_stratified_anytime | - | 0.001 | 0.000 | 0.007 | 800 | 0.000 | 0.000 | 0.001 | 4792 | 0.772 | 3188.194 |
| t | G4_stratified_fixed_alpha | - | 0.161 | 0.137 | 0.188 | 800 | 0.030 | 0.026 | 0.035 | 4792 | 0.987 | 4172.159 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 0.546 | 360.755 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 0.940 | 269.229 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 0.993 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 0.988 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 0.997 | 4140.795 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 0.936 | 3229.518 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4854 | 1.000 | 4121.012 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.086 | 0.126 | 0.447 | 0.996 | 19 |
| t | replay | 100 | 99.769 | 0.063 | 0.113 | 0.406 | 1.000 | 19 |
| t | replay | 200 | 149.798 | 0.053 | 0.112 | 0.391 | 1.000 | 19 |
| t | replay | 400 | 160.507 | 0.051 | 0.109 | 0.389 | 0.995 | 19 |
| t | replay | 800 | 195.589 | 0.049 | 0.105 | 0.367 | 1.000 | 19 |
| t | replay | 1600 | 242.853 | 0.045 | 0.102 | 0.349 | 1.000 | 19 |
| t | replay_fixed | 50 | 49.352 | 0.078 | 0.125 | 0.186 | 1.000 | 19 |
| t | replay_fixed | 100 | 80.022 | 0.068 | 0.120 | 0.132 |  | 19 |
| t | replay_fixed | 200 | 122.446 | 0.061 | 0.114 | 0.099 |  | 19 |
| t | replay_fixed | 400 | 133.786 | 0.055 | 0.111 | 0.098 |  | 19 |
| t | replay_fixed | 800 | 166.793 | 0.050 | 0.107 | 0.081 |  | 19 |
| t | replay_fixed | 1600 | 210.522 | 0.044 | 0.106 | 0.078 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.056 | 0.455 | 0.444 | 1.000 | 19 |
| t0 | replay | 100 | 88.863 | 0.036 | 0.455 | 0.444 | 1.000 | 19 |
| t0 | replay | 200 | 118.509 | 0.028 | 0.453 | 0.444 | 1.000 | 19 |
| t0 | replay | 400 | 124.592 | 0.026 | 0.456 | 0.444 | 1.000 | 19 |
| t0 | replay | 800 | 153.453 | 0.020 | 0.459 | 0.444 | 1.000 | 19 |
| t0 | replay | 1600 | 183.688 | 0.013 | 0.458 | 0.444 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 44.449 | 0.063 | 0.383 | 0.439 |  | 19 |
| t0 | replay_fixed | 100 | 72.547 | 0.053 | 0.383 | 0.462 |  | 19 |
| t0 | replay_fixed | 200 | 102.964 | 0.049 | 0.383 | 0.470 |  | 19 |
| t0 | replay_fixed | 400 | 107.458 | 0.047 | 0.382 | 0.491 |  | 19 |
| t0 | replay_fixed | 800 | 134.299 | 0.041 | 0.378 | 0.500 |  | 19 |
| t0 | replay_fixed | 1600 | 161.880 | 0.036 | 0.377 | 0.500 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.668 | 0.398 | 0.898 | 9 | 600 | 0.381 |
| t | 0.500 | G2_fresh_replay | hi | 0.594 | 0.261 | 0.903 | 6 | 360 | 0.381 |
| t | 0.500 | G2_fresh_replay | zh | 0.613 | 0.341 | 0.870 | 9 | 600 | 0.381 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.128 | 0.000 | 0.313 | 9 | 600 | 0.381 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.089 | 0.000 | 0.217 | 6 | 360 | 0.381 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.082 | 0.000 | 0.227 | 9 | 600 | 0.381 |
| t | 0.700 | G2_fresh_replay | es | 0.689 | 0.409 | 0.917 | 9 | 600 | 0.461 |
| t | 0.700 | G2_fresh_replay | hi | 0.650 | 0.319 | 0.939 | 6 | 360 | 0.461 |
| t | 0.700 | G2_fresh_replay | zh | 0.653 | 0.383 | 0.890 | 9 | 600 | 0.461 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.144 | 0.002 | 0.352 | 9 | 600 | 0.461 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.161 | 0.000 | 0.394 | 6 | 360 | 0.461 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.122 | 0.000 | 0.311 | 9 | 600 | 0.461 |
| t | 0.900 | G2_fresh_replay | es | 0.681 | 0.407 | 0.919 | 9 | 600 | 0.672 |
| t | 0.900 | G2_fresh_replay | hi | 0.706 | 0.372 | 0.944 | 6 | 360 | 0.672 |
| t | 0.900 | G2_fresh_replay | zh | 0.685 | 0.400 | 0.911 | 9 | 600 | 0.672 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.144 | 0.002 | 0.349 | 9 | 600 | 0.672 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.189 | 0.003 | 0.417 | 6 | 360 | 0.672 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.132 | 0.006 | 0.310 | 9 | 600 | 0.672 |
| t | 0.970 | G2_fresh_replay | es | 0.677 | 0.410 | 0.914 | 9 | 600 | 0.862 |
| t | 0.970 | G2_fresh_replay | hi | 0.772 | 0.444 | 0.997 | 6 | 360 | 0.862 |
| t | 0.970 | G2_fresh_replay | zh | 0.713 | 0.431 | 0.950 | 9 | 600 | 0.862 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.142 | 0.000 | 0.331 | 9 | 600 | 0.862 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.217 | 0.000 | 0.456 | 6 | 360 | 0.862 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.141 | 0.000 | 0.344 | 9 | 600 | 0.862 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.338 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.338 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.338 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.022 | 0.000 | 0.067 | 9 | 600 | 0.338 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.338 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.338 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.398 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.398 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.398 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.080 | 0.000 | 0.239 | 9 | 600 | 0.398 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.398 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.398 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.595 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.595 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.595 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.096 | 0.000 | 0.285 | 9 | 600 | 0.595 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.002 | 0.000 | 0.006 | 8 | 540 | 0.595 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.022 | 0.000 | 0.063 | 9 | 600 | 0.595 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.811 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.811 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.811 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.150 | 0.000 | 0.352 | 9 | 600 | 0.811 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.058 | 0.000 | 0.175 | 8 | 540 | 0.811 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.131 | 0.000 | 0.315 | 9 | 600 | 0.811 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.019 | 0.000 | 0.042 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 1000 |  | es | 0.172 | 0.008 | 0.397 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 1000 |  | hi | 0.337 | 0.004 | 0.671 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 1000 |  | zh | 0.279 | 0.008 | 0.556 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 2000 |  | zh | 0.275 | 0.000 | 0.556 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | es | 0.162 | 0.000 | 0.385 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | zh | 0.274 | 0.000 | 0.547 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | es | 0.161 | 0.000 | 0.383 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | zh | 0.274 | 0.000 | 0.556 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.044 | 0.000 | 0.089 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.190 | 0.028 | 0.424 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.337 | 0.025 | 0.671 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.271 | 0.040 | 0.531 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.078 | 0.000 | 0.167 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.217 | 0.050 | 0.442 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.354 | 0.062 | 0.671 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.254 | 0.042 | 0.471 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.064 | 0.000 | 0.128 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.200 | 0.050 | 0.400 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.288 | 0.037 | 0.562 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.218 | 0.032 | 0.424 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.158 | 0.000 | 0.369 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.300 | 0.000 | 0.617 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.203 | 0.000 | 0.425 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.006 | 0.000 | 0.014 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.157 | 0.006 | 0.360 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.238 | 0.004 | 0.487 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.163 | 0.008 | 0.379 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.008 | 0.000 | 0.019 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.153 | 0.006 | 0.358 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.167 | 0.000 | 0.375 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.104 | 0.000 | 0.276 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.144 | 0.000 | 0.350 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.250 | 0.000 | 0.517 | 6 | 240 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.147 | 0.000 | 0.347 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.124 | 0.000 | 0.312 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.100 | 0.000 | 0.267 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.078 | 0.000 | 0.228 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.082 | 0.000 | 0.204 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.029 | 0.000 | 0.079 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.072 | 0.000 | 0.217 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.108 | 0.000 | 0.269 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.100 | 0.000 | 0.225 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.097 | 0.000 | 0.269 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.072 | 0.000 | 0.200 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.008 | 0.000 | 0.025 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.050 | 0.000 | 0.150 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.031 | 0.000 | 0.081 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 6 | 240 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.017 | 0.000 | 0.050 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.004 | 0.000 | 0.011 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.347 | 0.111 | 0.617 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.434 | 0.128 | 0.744 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.333 | 0.072 | 0.592 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.311 | 0.089 | 0.578 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.425 | 0.125 | 0.738 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.276 | 0.046 | 0.508 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.278 | 0.056 | 0.539 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.419 | 0.125 | 0.731 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.207 | 0.038 | 0.417 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.269 | 0.056 | 0.547 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.428 | 0.125 | 0.741 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.157 | 0.000 | 0.375 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.114 | 0.000 | 0.336 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.019 | 0.000 | 0.053 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.108 | 0.000 | 0.325 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.008 | 0.000 | 0.025 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.108 | 0.000 | 0.325 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.008 | 0.000 | 0.025 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.100 | 0.000 | 0.300 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.008 | 0.000 | 0.025 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.103 | 0.000 | 0.303 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.017 | 0.000 | 0.044 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.092 | 0.000 | 0.275 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.103 | 0.000 | 0.308 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.008 | 0.000 | 0.025 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.092 | 0.000 | 0.275 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.061 | 0.000 | 0.183 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.053 | 0.000 | 0.158 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.039 | 0.000 | 0.117 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.380 | 0.310 | 0.203 | 0.268 |
| es | 0.156 | 0.145 | 0.203 | 0.152 |
| hi | 0.302 | 0.285 | 0.467 | 0.273 |
| zh | 0.365 | 0.335 | 0.289 | 0.390 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | zh |
|---|---|---|---|---|
| en | 0.370 | 0.577 | 0.711 | 0.817 |
| es | 0.387 | 0.142 | 0.239 | 0.673 |
| hi | 0.744 | 0.563 | 0.442 | 0.848 |
| zh | 0.356 | 0.342 | 0.267 | 0.350 |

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
| en | 0.000 | 0.500 | 0.333 | 0.200 |
| es | 0.429 | 0.000 | 0.333 | 0.300 |
| hi | 0.857 | 0.500 | 0.000 | 0.600 |
| zh | 0.429 | 0.200 | 0.111 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.661 | 0.917 | 0.817 |
| model_swap | 1.000 | 0.500 |  | 0.839 |
| prompt |  | 0.975 |  | 1.000 |
| quantization | 0.772 | 0.661 |  | 0.856 |
| retriever | 1.000 | 0.667 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.706 | 1.000 | 0.906 |
| model_swap | 1.000 | 0.508 |  | 0.983 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 0.667 | 0.667 |  | 0.761 |
| retriever | 1.000 | 0.672 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.622 | 0.500 | 0.783 |
| model_swap | 1.000 | 0.483 |  | 0.761 |
| prompt |  | 0.967 |  | 1.000 |
| quantization | 0.772 | 0.650 |  | 0.794 |
| retriever | 1.000 | 0.633 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.772 | 0.750 | 0.994 |
| model_swap | 1.000 | 0.517 |  | 0.950 |
| prompt |  | 0.858 |  | 1.000 |
| quantization | 0.694 | 0.378 |  | 0.522 |
| retriever | 1.000 | 0.856 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.983 | 0.300 | 0.956 |
| model_swap | 1.000 | 1.000 | 0.050 | 0.756 |
| prompt |  | 0.942 |  | 1.000 |
| quantization | 0.958 | 0.733 | 0.117 | 0.617 |
| retriever | 1.000 | 1.000 | 0.200 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.983 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.317 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 0.875 | 1.000 | 0.817 | 0.494 |
| retriever | 1.000 | 1.000 | 1.000 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.117 | 0.906 |
| model_swap | 1.000 | 1.000 | 0.083 | 0.872 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 1.000 | 0.083 | 0.900 |
| retriever | 1.000 | 0.992 | 0.117 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.958 | 1.000 | 0.900 |
| retriever | 1.000 | 1.000 | 1.000 |  |
