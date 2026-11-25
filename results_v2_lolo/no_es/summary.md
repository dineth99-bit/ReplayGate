# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.001 | -0.008 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.044 | -0.053 | -0.003 | -0.032 | 0.177 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.012 | -0.020 | 0.006 | 0.048 | 0.135 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.168 | 0.187 | 0.091 | -0.004 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.064 | 0.069 | 0.062 | 0.099 | -0.186 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.087 | 0.083 | 0.153 | 0.116 | 0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.024 | -0.027 | 0.027 | -0.003 | -0.118 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.059 | -0.066 | 0.001 | -0.035 | 0.000 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.004 | 0.004 | 0.007 | -0.002 | 0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.003 | 0.006 | -0.018 | -0.026 | -0.020 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.020 | -0.026 | 0.020 | 0.035 | 0.016 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.136 | 0.140 | 0.134 | 0.011 | 0.196 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.080 | 0.087 | 0.063 | -0.016 | 0.024 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.064 | -0.069 | -0.062 | -0.099 | 0.186 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.023 | 0.014 | 0.091 | 0.017 | 0.198 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.006 | 0.006 | 0.014 | -0.007 | -0.007 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.005 | 0.002 | 0.063 | -0.009 | -0.037 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.122 | 0.109 | 0.251 | 0.215 | 0.103 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.042 | 0.046 | 0.014 | 0.006 | 0.043 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.087 | -0.083 | -0.153 | -0.116 | -0.012 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.023 | -0.014 | -0.091 | -0.017 | -0.198 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.043 | 0.044 | 0.036 | 0.043 | 0.039 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.024 | 0.027 | -0.027 | 0.003 | 0.118 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.001 | 0.000 | -0.003 | -0.025 | -0.005 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.042 | -0.052 | -0.007 | -0.035 | 0.255 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.009 | -0.020 | 0.010 | 0.075 | 0.195 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.181 | 0.200 | 0.090 | 0.013 | 0.015 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.071 | 0.072 | 0.090 | 0.113 | -0.120 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.092 | 0.090 | 0.147 | 0.082 | 0.045 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.007 | 0.007 | 0.028 | 0.020 | -0.083 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.044 | -0.050 | -0.005 | -0.003 | 0.010 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.005 | -0.013 | -0.007 | -0.005 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.005 | 0.010 | -0.037 | -0.013 | -0.033 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.020 | -0.025 | -0.005 | 0.030 | 0.030 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.147 | 0.155 | 0.105 | 0.028 | 0.182 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.085 | 0.095 | 0.035 | -0.003 | 0.022 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.071 | -0.072 | -0.090 | -0.113 | 0.120 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.021 | 0.018 | 0.058 | -0.030 | 0.165 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.011 | -0.013 | 0.000 | -0.003 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.013 | 0.013 | 0.045 | 0.020 | -0.072 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.104 | 0.098 | 0.145 | 0.195 | 0.070 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.051 | 0.055 | 0.013 | 0.048 | 0.022 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.092 | -0.090 | -0.147 | -0.082 | -0.045 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.021 | -0.018 | -0.058 | 0.030 | -0.165 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.001 | -0.005 | 0.028 | 0.055 | 0.055 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.007 | -0.007 | -0.028 | -0.020 | 0.083 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.360 | 0.339 | 0.381 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.001 | 0.000 | 0.004 | 2000 |
| t | G0_raw_stale | random | 0.291 | 0.272 | 0.312 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.044 | 0.036 | 0.054 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.035 | 0.027 | 0.043 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.983 | 0.976 | 0.987 | 2000 |
| t | G2_fresh_replay | amplified | 0.041 | 0.033 | 0.051 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.043 | 0.035 | 0.053 | 2000 |
| t | G2_fresh_replay | random | 0.028 | 0.021 | 0.036 | 2000 |
| t | G2_fresh_replay | replay | 0.038 | 0.030 | 0.047 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.030 | 0.023 | 0.038 | 2000 |
| t | G3L_per_language | - | 0.106 | 0.094 | 0.121 | 2000 |
| t | G3_representative | - | 0.042 | 0.034 | 0.051 | 2000 |
| t | G4_stratified | - | 0.009 | 0.006 | 0.015 | 2000 |
| t | G4_stratified_anytime | - | 0.001 | 0.000 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.022 | 0.016 | 0.029 | 2000 |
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
| t | G0_raw_stale | amplified | 0.967 | 0.941 | 0.992 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.389 | 0.176 | 0.617 | 10 | 1000 |
| t | G0_raw_stale | random | 0.937 | 0.875 | 0.987 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.749 | 0.568 | 0.924 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.156 | 0.015 | 0.366 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.716 | 0.515 | 0.908 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.775 | 0.598 | 0.927 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.674 | 0.440 | 0.886 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.730 | 0.528 | 0.910 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.255 | 0.048 | 0.499 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.935 | 0.879 | 0.980 | 10 | 1000 |
| t | G3L_per_language | - | 0.999 | 0.997 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.915 | 0.749 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.998 | 0.994 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.937 | 0.875 | 0.980 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.998 | 0.995 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.897 | 0.743 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | cross_rendered | 0.444 | 0.136 | 0.766 | 9 | 900 |
| t0 | G0_raw_stale | random | 0.924 | 0.824 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | amplified | 0.731 | 0.457 | 0.957 | 9 | 900 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.261 | 0.068 | 0.528 | 9 | 900 |
| t0 | G1_stale_mcnemar | random | 0.752 | 0.489 | 0.991 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G2_fresh_replay | amplified | 0.731 | 0.457 | 0.957 | 9 | 900 |
| t0 | G2_fresh_replay | cross_rendered | 0.261 | 0.068 | 0.528 | 9 | 900 |
| t0 | G2_fresh_replay | random | 0.752 | 0.489 | 0.991 | 9 | 900 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G3L_per_language | - | 0.971 | 0.913 | 1.000 | 9 | 900 |
| t0 | G3_representative | - | 0.908 | 0.782 | 1.000 | 9 | 900 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G4_stratified_anytime | - | 0.879 | 0.677 | 1.000 | 9 | 900 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 9 | 900 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.051 | 0.017 | 0.091 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.340 | 0.167 | 0.538 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.046 | 0.016 | 0.087 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.141 | 0.036 | 0.266 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.469 | 0.257 | 0.689 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.158 | 0.043 | 0.297 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.127 | 0.034 | 0.244 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.184 | 0.054 | 0.349 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.151 | 0.042 | 0.288 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.414 | 0.206 | 0.644 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.111 | 0.037 | 0.229 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.243 | 0.072 | 0.427 | 18 | 1800 |
| population | t | G3_representative | - | 0.047 | 0.000 | 0.141 | 18 | 1800 |
| population | t | G4_stratified | - | 0.185 | 0.026 | 0.354 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.183 | 0.057 | 0.342 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.199 | 0.041 | 0.371 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.136 | 0.036 | 0.263 | 19 | 1900 |
| population | t0 | G0_raw_stale | cross_rendered | 0.263 | 0.101 | 0.472 | 19 | 1900 |
| population | t0 | G0_raw_stale | random | 0.055 | 0.015 | 0.109 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay_fixed | 0.526 | 0.316 | 0.737 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | amplified | 0.151 | 0.034 | 0.298 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.350 | 0.158 | 0.564 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | random | 0.118 | 0.005 | 0.261 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.493 | 0.268 | 0.723 | 19 | 1900 |
| population | t0 | G2_fresh_replay | amplified | 0.151 | 0.034 | 0.298 | 19 | 1900 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.350 | 0.158 | 0.564 | 19 | 1900 |
| population | t0 | G2_fresh_replay | random | 0.118 | 0.005 | 0.261 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.493 | 0.268 | 0.723 | 19 | 1900 |
| population | t0 | G3L_per_language | - | 0.281 | 0.112 | 0.455 | 19 | 1900 |
| population | t0 | G3_representative | - | 0.045 | 0.001 | 0.113 | 19 | 1900 |
| population | t0 | G4_stratified | - | 0.466 | 0.255 | 0.685 | 19 | 1900 |
| population | t0 | G4_stratified_anytime | - | 0.216 | 0.063 | 0.381 | 19 | 1900 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.471 | 0.260 | 0.685 | 19 | 1900 |
| any_language | t | G0_raw_stale | amplified | 0.312 | 0.127 | 0.501 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.672 | 0.478 | 0.851 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.359 | 0.157 | 0.562 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 0.889 | 0.722 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.111 | 0.000 | 0.278 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | amplified | 0.472 | 0.271 | 0.673 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.802 | 0.611 | 0.959 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.491 | 0.280 | 0.697 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 0.889 | 0.722 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.111 | 0.000 | 0.278 | 18 | 1800 |
| any_language | t | G2_fresh_replay | amplified | 0.454 | 0.257 | 0.658 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.501 | 0.306 | 0.708 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.481 | 0.275 | 0.691 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.746 | 0.547 | 0.921 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.291 | 0.116 | 0.483 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.052 | 0.004 | 0.123 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.381 | 0.167 | 0.603 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.119 | 0.004 | 0.263 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.203 | 0.069 | 0.369 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.099 | 0.003 | 0.229 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | amplified | 0.334 | 0.143 | 0.523 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.684 | 0.473 | 0.888 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | random | 0.407 | 0.224 | 0.607 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | replay | 0.895 | 0.737 | 1.000 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.105 | 0.000 | 0.263 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.489 | 0.288 | 0.683 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.771 | 0.580 | 0.940 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | random | 0.537 | 0.319 | 0.748 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.895 | 0.737 | 1.000 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.072 | 0.000 | 0.197 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | amplified | 0.489 | 0.288 | 0.683 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.771 | 0.580 | 0.940 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | random | 0.537 | 0.319 | 0.748 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | replay | 0.895 | 0.737 | 1.000 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.072 | 0.000 | 0.197 | 19 | 1900 |
| any_language | t0 | G3L_per_language | - | 0.109 | 0.031 | 0.206 | 19 | 1900 |
| any_language | t0 | G3_representative | - | 0.448 | 0.249 | 0.662 | 19 | 1900 |
| any_language | t0 | G4_stratified | - | 0.055 | 0.001 | 0.162 | 19 | 1900 |
| any_language | t0 | G4_stratified_anytime | - | 0.309 | 0.123 | 0.500 | 19 | 1900 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.054 | 0.000 | 0.159 | 19 | 1900 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.028 | 0.000 | 0.057 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.642 | 0.400 | 0.860 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.037 | 0.003 | 0.071 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.219 | 0.023 | 0.414 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.840 | 0.620 | 0.992 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.226 | 0.057 | 0.409 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.162 | 0.040 | 0.290 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.318 | 0.084 | 0.567 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.196 | 0.057 | 0.352 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.717 | 0.459 | 0.938 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.071 | 0.020 | 0.127 | 9 | 900 |
| en | t | G3L_per_language | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| en | t | G3_representative | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G4_stratified | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.069 | 0.000 | 0.136 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.002 | 0.000 | 0.006 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.429 | 0.141 | 0.823 | 7 | 700 |
| en | t0 | G0_raw_stale | random | 0.003 | 0.000 | 0.009 | 7 | 700 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | amplified | 0.073 | 0.011 | 0.151 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.664 | 0.379 | 0.913 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | random | 0.057 | 0.003 | 0.160 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | amplified | 0.073 | 0.011 | 0.151 | 7 | 700 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.664 | 0.379 | 0.913 | 7 | 700 |
| en | t0 | G2_fresh_replay | random | 0.057 | 0.003 | 0.160 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified_anytime | - | 0.016 | 0.000 | 0.047 | 7 | 700 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| zh | t | G0_raw_stale | amplified | 0.206 | 0.011 | 0.469 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.612 | 0.384 | 0.824 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.237 | 0.031 | 0.498 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.336 | 0.105 | 0.588 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.844 | 0.632 | 0.984 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.352 | 0.111 | 0.602 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.343 | 0.112 | 0.591 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.378 | 0.149 | 0.639 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.365 | 0.121 | 0.626 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.758 | 0.511 | 0.960 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.244 | 0.050 | 0.492 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.060 | 0.000 | 0.166 | 10 | 1000 |
| zh | t | G3_representative | - | 0.285 | 0.081 | 0.568 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.137 | 0.000 | 0.325 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.188 | 0.003 | 0.421 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.119 | 0.000 | 0.302 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.185 | 0.024 | 0.408 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.600 | 0.306 | 0.887 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.193 | 0.045 | 0.378 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.351 | 0.116 | 0.616 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.765 | 0.515 | 0.986 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.384 | 0.101 | 0.675 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.351 | 0.116 | 0.616 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.765 | 0.515 | 0.986 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.384 | 0.101 | 0.675 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.073 | 0.000 | 0.163 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.252 | 0.060 | 0.496 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.004 | 0.000 | 0.010 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.277 | 0.021 | 0.551 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.268 | 0.018 | 0.537 | 6 | 600 |
| hi | t | G0_raw_stale | cross_rendered | 0.745 | 0.457 | 0.965 | 6 | 600 |
| hi | t | G0_raw_stale | random | 0.333 | 0.023 | 0.670 | 6 | 600 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | amplified | 0.462 | 0.140 | 0.825 | 6 | 600 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.938 | 0.827 | 0.998 | 6 | 600 |
| hi | t | G1_stale_mcnemar | random | 0.452 | 0.128 | 0.833 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G2_fresh_replay | amplified | 0.413 | 0.093 | 0.807 | 6 | 600 |
| hi | t | G2_fresh_replay | cross_rendered | 0.435 | 0.113 | 0.805 | 6 | 600 |
| hi | t | G2_fresh_replay | random | 0.455 | 0.133 | 0.827 | 6 | 600 |
| hi | t | G2_fresh_replay | replay | 0.767 | 0.433 | 1.000 | 6 | 600 |
| hi | t | G2_fresh_replay | replay_fixed | 0.248 | 0.050 | 0.543 | 6 | 600 |
| hi | t | G3L_per_language | - | 0.048 | 0.000 | 0.142 | 6 | 600 |
| hi | t | G3_representative | - | 0.337 | 0.003 | 0.673 | 6 | 600 |
| hi | t | G4_stratified | - | 0.120 | 0.000 | 0.357 | 6 | 600 |
| hi | t | G4_stratified_anytime | - | 0.237 | 0.033 | 0.520 | 6 | 600 |
| hi | t | G4_stratified_fixed_alpha | - | 0.095 | 0.000 | 0.282 | 6 | 600 |
| hi | t0 | G0_raw_stale | amplified | 0.223 | 0.004 | 0.549 | 9 | 900 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.672 | 0.357 | 0.981 | 9 | 900 |
| hi | t0 | G0_raw_stale | random | 0.394 | 0.108 | 0.698 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.367 | 0.137 | 0.638 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.813 | 0.567 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | random | 0.486 | 0.191 | 0.780 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | amplified | 0.367 | 0.137 | 0.638 | 9 | 900 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.813 | 0.567 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | random | 0.486 | 0.191 | 0.780 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G3L_per_language | - | 0.136 | 0.000 | 0.334 | 9 | 900 |
| hi | t0 | G3_representative | - | 0.443 | 0.111 | 0.777 | 9 | 900 |
| hi | t0 | G4_stratified | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| hi | t0 | G4_stratified_anytime | - | 0.327 | 0.049 | 0.634 | 9 | 900 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t | G0_raw_stale | amplified | 0.284 | 0.075 | 0.537 | 10 | 1000 |
| sw | t | G0_raw_stale | cross_rendered | 0.708 | 0.456 | 0.912 | 10 | 1000 |
| sw | t | G0_raw_stale | random | 0.358 | 0.125 | 0.620 | 10 | 1000 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | amplified | 0.478 | 0.226 | 0.720 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.853 | 0.631 | 0.988 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | random | 0.563 | 0.313 | 0.793 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | amplified | 0.473 | 0.237 | 0.722 | 10 | 1000 |
| sw | t | G2_fresh_replay | cross_rendered | 0.558 | 0.303 | 0.812 | 10 | 1000 |
| sw | t | G2_fresh_replay | random | 0.545 | 0.294 | 0.788 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay | 0.836 | 0.600 | 0.984 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay_fixed | 0.207 | 0.024 | 0.439 | 10 | 1000 |
| sw | t | G3L_per_language | - | 0.002 | 0.000 | 0.005 | 10 | 1000 |
| sw | t | G3_representative | - | 0.385 | 0.102 | 0.683 | 10 | 1000 |
| sw | t | G4_stratified | - | 0.007 | 0.000 | 0.016 | 10 | 1000 |
| sw | t | G4_stratified_anytime | - | 0.103 | 0.037 | 0.168 | 10 | 1000 |
| sw | t | G4_stratified_fixed_alpha | - | 0.003 | 0.000 | 0.006 | 10 | 1000 |
| sw | t0 | G0_raw_stale | amplified | 0.312 | 0.095 | 0.553 | 12 | 1200 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.753 | 0.508 | 0.983 | 12 | 1200 |
| sw | t0 | G0_raw_stale | random | 0.478 | 0.232 | 0.736 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.508 | 0.276 | 0.745 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.860 | 0.662 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | random | 0.608 | 0.337 | 0.850 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | amplified | 0.508 | 0.276 | 0.745 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.860 | 0.662 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | random | 0.608 | 0.337 | 0.850 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G3L_per_language | - | 0.051 | 0.000 | 0.118 | 12 | 1200 |
| sw | t0 | G3_representative | - | 0.523 | 0.249 | 0.773 | 12 | 1200 |
| sw | t0 | G4_stratified | - | 0.002 | 0.000 | 0.005 | 12 | 1200 |
| sw | t0 | G4_stratified_anytime | - | 0.248 | 0.064 | 0.459 | 12 | 1200 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 12 | 1200 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.123 | 0.565 | 0.250 | 0.740 | False | 0.569 | 0.250 |
| t | qwen3-8b | qwen3-8b-q8 | 0.127 | 0.608 | 0.268 | 0.795 | False | 0.599 | 0.272 |
| t | qwen3-8b | qwen3-8b-q4 | 0.067 | 0.545 | 0.211 | 0.592 | False | 0.540 | 0.219 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.096 | 0.644 | 0.210 | 0.762 | False | 0.650 | 0.209 |
| t | qwen3-8b | qwen3-8b-k2 | 0.276 | 0.892 | 0.128 | 0.953 | False | 0.890 | 0.127 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.185 | 0.753 | 0.187 | 0.837 | False | 0.746 | 0.195 |
| t | qwen3-8b | llama31-8b-bf16 | 0.194 | 0.561 | 0.326 | 0.725 | False | 0.558 | 0.329 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.086 | 0.497 | 0.179 | 0.682 | False | 0.502 | 0.168 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.047 | 0.444 | 0.148 | 0.574 | False | 0.446 | 0.147 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.185 | 0.753 | 0.184 | 0.837 | False | 0.756 | 0.188 |
| t | gemma3-12b | gemma3-12b-q8 | 0.186 | 0.705 | 0.195 | 0.825 | False | 0.704 | 0.186 |
| t | gemma3-12b | gemma3-12b-q4 | 0.185 | 0.702 | 0.177 | 0.830 | False | 0.697 | 0.170 |
| t | gemma3-12b | gemma3-12b-qat | 0.161 | 0.676 | 0.181 | 0.785 | False | 0.671 | 0.174 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.312 | 0.850 | 0.228 | 0.943 | False | 0.852 | 0.237 |
| t | gemma3-12b | gemma3-12b-k2 | 0.267 | 0.890 | 0.114 | 0.945 | False | 0.888 | 0.114 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.123 | 0.565 | 0.161 | 0.740 | False | 0.567 | 0.159 |
| t | gemma3-12b | llama31-8b-bf16 | 0.194 | 0.561 | 0.314 | 0.725 | False | 0.562 | 0.315 |
| t | llama31-8b | llama31-8b-bf16 | 0.194 | 0.561 | 0.235 | 0.725 | False | 0.563 | 0.232 |
| t | llama31-8b | llama31-8b-q8 | 0.199 | 0.576 | 0.278 | 0.686 | False | 0.574 | 0.276 |
| t | llama31-8b | llama31-8b-q4 | 0.186 | 0.550 | 0.262 | 0.707 | False | 0.551 | 0.254 |
| t | llama31-8b | llama32-3b-bf16 | 0.337 | 0.711 | 0.521 | 0.807 | False | 0.709 | 0.506 |
| t | llama31-8b | llama31-8b-k2 | 0.238 | 0.731 | 0.228 | 0.858 | False | 0.733 | 0.227 |
| t | llama31-8b | qwen3-8b-bf16 | 0.123 | 0.565 | 0.114 | 0.740 | False | 0.567 | 0.115 |
| t | llama31-8b | gemma3-12b-bf16 | 0.185 | 0.753 | 0.121 | 0.837 | False | 0.751 | 0.119 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.086 | 0.497 | 0.180 | 0.682 | False | 0.496 | 0.181 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.121 | 0.589 | 0.260 | 0.730 | False | 0.590 | 0.262 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.123 | 0.565 | 0.229 | 0.740 | False | 0.559 | 0.222 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.097 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.056 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.089 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.279 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.190 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.105 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.054 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.174 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.149 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.316 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.254 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.190 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.190 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.203 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.295 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.242 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.105 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.106 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.193 | 0.167 | 0.221 | 800 | 0.036 | 0.031 | 0.041 | 4843 | 0.483 | 483.056 |
| t | G2_fresh_replay | replay_fixed | 0.185 | 0.160 | 0.213 | 800 | 0.033 | 0.028 | 0.038 | 4843 | 0.902 | 391.673 |
| t | G3L_per_language | - | 0.527 | 0.493 | 0.562 | 800 | 0.118 | 0.109 | 0.127 | 4843 | 0.999 | 4000.000 |
| t | G3_representative | - | 0.229 | 0.201 | 0.259 | 800 | 0.044 | 0.039 | 0.051 | 4843 | 0.902 | 4000.000 |
| t | G4_stratified | - | 0.004 | 0.001 | 0.011 | 800 | 0.001 | 0.000 | 0.002 | 4843 | 0.929 | 4182.604 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.009 | 800 | 0.000 | 0.000 | 0.002 | 4843 | 0.799 | 3303.711 |
| t | G4_stratified_fixed_alpha | - | 0.156 | 0.133 | 0.183 | 800 | 0.029 | 0.025 | 0.034 | 4843 | 0.998 | 4152.228 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.288 | 387.843 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.930 | 230.807 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.980 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.946 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.979 | 4126.878 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.914 | 3324.109 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4917 | 0.987 | 4108.492 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.087 | 0.117 | 0.473 | 1.000 | 19 |
| t | replay | 100 | 99.962 | 0.059 | 0.104 | 0.436 | 0.996 | 19 |
| t | replay | 200 | 149.725 | 0.048 | 0.100 | 0.407 | 1.000 | 19 |
| t | replay | 400 | 161.380 | 0.044 | 0.100 | 0.417 | 1.000 | 19 |
| t | replay | 800 | 201.563 | 0.041 | 0.099 | 0.425 | 0.997 | 19 |
| t | replay | 1600 | 263.104 | 0.037 | 0.097 | 0.433 | 0.997 | 19 |
| t | replay_fixed | 50 | 49.999 | 0.080 | 0.132 | 0.203 | 1.000 | 19 |
| t | replay_fixed | 100 | 85.862 | 0.064 | 0.126 | 0.131 |  | 19 |
| t | replay_fixed | 200 | 120.738 | 0.056 | 0.124 | 0.106 |  | 19 |
| t | replay_fixed | 400 | 126.099 | 0.054 | 0.124 | 0.116 |  | 19 |
| t | replay_fixed | 800 | 158.860 | 0.046 | 0.126 | 0.118 |  | 19 |
| t | replay_fixed | 1600 | 206.764 | 0.042 | 0.128 | 0.165 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.057 | 0.431 | 0.474 | 1.000 | 19 |
| t0 | replay | 100 | 93.071 | 0.036 | 0.431 | 0.474 | 1.000 | 19 |
| t0 | replay | 200 | 119.511 | 0.030 | 0.429 | 0.474 | 1.000 | 19 |
| t0 | replay | 400 | 127.389 | 0.028 | 0.428 | 0.474 | 1.000 | 19 |
| t0 | replay | 800 | 162.341 | 0.023 | 0.425 | 0.474 | 1.000 | 19 |
| t0 | replay | 1600 | 207.880 | 0.017 | 0.421 | 0.474 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 49.106 | 0.058 | 0.386 | 0.482 |  | 19 |
| t0 | replay_fixed | 100 | 78.869 | 0.048 | 0.388 | 0.500 |  | 19 |
| t0 | replay_fixed | 200 | 96.996 | 0.045 | 0.387 | 0.496 |  | 19 |
| t0 | replay_fixed | 400 | 103.681 | 0.041 | 0.387 | 0.511 |  | 19 |
| t0 | replay_fixed | 800 | 133.243 | 0.035 | 0.385 | 0.524 |  | 19 |
| t0 | replay_fixed | 1600 | 169.217 | 0.029 | 0.386 | 0.526 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | hi | 0.719 | 0.392 | 1.000 | 6 | 360 | 0.293 |
| t | 0.500 | G2_fresh_replay | sw | 0.783 | 0.519 | 1.000 | 9 | 600 | 0.293 |
| t | 0.500 | G2_fresh_replay | zh | 0.798 | 0.555 | 0.994 | 9 | 600 | 0.293 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.078 | 0.000 | 0.233 | 6 | 360 | 0.293 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.293 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.096 | 0.000 | 0.274 | 9 | 600 | 0.293 |
| t | 0.700 | G2_fresh_replay | hi | 0.733 | 0.400 | 0.997 | 6 | 360 | 0.362 |
| t | 0.700 | G2_fresh_replay | sw | 0.793 | 0.550 | 0.996 | 9 | 600 | 0.362 |
| t | 0.700 | G2_fresh_replay | zh | 0.786 | 0.535 | 0.991 | 9 | 600 | 0.362 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.081 | 0.000 | 0.242 | 6 | 360 | 0.362 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.362 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.111 | 0.000 | 0.285 | 9 | 600 | 0.362 |
| t | 0.900 | G2_fresh_replay | hi | 0.767 | 0.439 | 0.997 | 6 | 360 | 0.569 |
| t | 0.900 | G2_fresh_replay | sw | 0.815 | 0.583 | 0.993 | 9 | 600 | 0.569 |
| t | 0.900 | G2_fresh_replay | zh | 0.747 | 0.480 | 0.987 | 9 | 600 | 0.569 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.111 | 0.000 | 0.333 | 6 | 360 | 0.569 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.003 | 0.000 | 0.007 | 9 | 600 | 0.569 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.130 | 0.000 | 0.315 | 9 | 600 | 0.569 |
| t | 0.970 | G2_fresh_replay | hi | 0.789 | 0.467 | 0.997 | 6 | 360 | 0.798 |
| t | 0.970 | G2_fresh_replay | sw | 0.806 | 0.594 | 0.968 | 9 | 600 | 0.798 |
| t | 0.970 | G2_fresh_replay | zh | 0.726 | 0.446 | 0.954 | 9 | 600 | 0.798 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.131 | 0.000 | 0.381 | 6 | 360 | 0.798 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.005 | 0.000 | 0.012 | 9 | 600 | 0.798 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.135 | 0.000 | 0.335 | 9 | 600 | 0.798 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.257 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.257 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.257 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.257 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.257 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.257 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.308 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.308 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.308 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.308 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.308 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.308 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.495 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.495 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.495 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.495 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.495 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.495 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.744 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.744 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.744 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.023 | 0.000 | 0.069 | 8 | 540 | 0.744 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.018 | 0.000 | 0.055 | 10 | 720 | 0.744 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.074 | 0.000 | 0.181 | 9 | 600 | 0.744 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.017 | 0.000 | 0.033 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | hi | 0.342 | 0.008 | 0.675 | 6 | 240 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | sw | 0.383 | 0.117 | 0.664 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | zh | 0.274 | 0.017 | 0.556 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | sw | 0.344 | 0.111 | 0.622 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | zh | 0.256 | 0.000 | 0.544 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | sw | 0.356 | 0.111 | 0.633 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | zh | 0.261 | 0.000 | 0.556 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 8000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 8000 |  | sw | 0.325 | 0.094 | 0.603 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 8000 |  | zh | 0.246 | 0.000 | 0.515 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.033 | 0.000 | 0.072 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.217 | 0.021 | 0.533 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.147 | 0.064 | 0.231 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.235 | 0.014 | 0.469 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.036 | 0.000 | 0.083 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.204 | 0.021 | 0.517 | 6 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.078 | 0.031 | 0.125 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.210 | 0.004 | 0.435 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.042 | 0.003 | 0.094 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.188 | 0.017 | 0.479 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.060 | 0.013 | 0.114 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.175 | 0.008 | 0.392 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.167 | 0.000 | 0.450 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.050 | 0.006 | 0.103 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.196 | 0.000 | 0.424 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.113 | 0.000 | 0.329 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.008 | 0.000 | 0.017 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.144 | 0.000 | 0.356 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.008 | 0.000 | 0.019 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.125 | 0.004 | 0.350 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.015 | 0.003 | 0.029 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.125 | 0.000 | 0.325 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.138 | 0.000 | 0.404 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.007 | 0.000 | 0.017 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.133 | 0.000 | 0.333 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.083 | 0.000 | 0.250 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.092 | 0.000 | 0.269 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.050 | 0.000 | 0.150 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.056 | 0.000 | 0.167 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.058 | 0.000 | 0.175 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.081 | 0.000 | 0.236 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.017 | 0.000 | 0.050 | 6 | 240 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.042 | 0.000 | 0.125 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.004 | 0.000 | 0.011 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.441 | 0.128 | 0.753 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.532 | 0.237 | 0.805 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.322 | 0.078 | 0.589 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.438 | 0.125 | 0.750 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.514 | 0.214 | 0.800 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.254 | 0.046 | 0.508 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.428 | 0.125 | 0.741 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.495 | 0.200 | 0.792 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.211 | 0.008 | 0.450 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.425 | 0.125 | 0.738 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.490 | 0.190 | 0.790 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.139 | 0.000 | 0.342 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.003 | 0.000 | 0.008 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.003 | 0.000 | 0.008 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.003 | 0.000 | 0.008 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.006 | 0.000 | 0.014 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.003 | 0.000 | 0.008 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | hi | sw | zh |
|---|---|---|---|---|
| en | 0.356 | 0.211 | 0.222 | 0.267 |
| hi | 0.291 | 0.458 | 0.188 | 0.272 |
| sw | 0.104 | 0.089 | 0.180 | 0.045 |
| zh | 0.343 | 0.242 | 0.177 | 0.375 |

## Language transfer: t_cross_rendered

| source_lang | en | hi | sw | zh |
|---|---|---|---|---|
| en | 0.361 | 0.714 | 0.668 | 0.820 |
| hi | 0.744 | 0.456 | 0.555 | 0.818 |
| sw | 0.806 | 0.800 | 0.197 | 0.748 |
| zh | 0.367 | 0.231 | 0.070 | 0.388 |

## Language transfer: t0_native

| source_lang | en | hi | sw | zh |
|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 |
| hi | 0.000 | 0.000 | 0.000 | 0.000 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t0_cross_rendered

| source_lang | en | hi | sw | zh |
|---|---|---|---|---|
| en | 0.000 | 0.331 | 0.417 | 0.200 |
| hi | 0.857 | 0.000 | 0.250 | 0.600 |
| sw | 1.000 | 0.556 | 0.000 | 0.400 |
| zh | 0.429 | 0.111 | 0.000 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.900 | 0.983 | 0.878 |
| model_swap | 1.000 | 0.925 |  | 0.844 |
| prompt |  | 0.858 |  | 1.000 |
| quantization | 0.861 | 0.639 |  | 0.950 |
| retriever | 1.000 | 0.878 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.950 | 1.000 | 0.928 |
| model_swap | 1.000 | 0.992 |  | 0.994 |
| prompt |  | 0.800 |  | 1.000 |
| quantization | 0.894 | 0.744 |  | 0.672 |
| retriever | 1.000 | 0.972 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.650 | 0.533 | 0.794 |
| model_swap | 1.000 | 0.483 |  | 0.828 |
| prompt |  | 0.908 |  | 1.000 |
| quantization | 0.839 | 0.622 |  | 0.839 |
| retriever | 1.000 | 0.622 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.867 | 0.800 | 0.978 |
| model_swap | 1.000 | 0.783 |  | 0.967 |
| prompt |  | 0.692 |  | 1.000 |
| quantization | 0.772 | 0.267 |  | 0.517 |
| retriever | 1.000 | 0.906 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.767 | 0.083 | 0.894 |
| model_swap | 1.000 | 0.783 | 0.000 | 0.794 |
| prompt |  | 0.758 |  | 1.000 |
| quantization | 0.867 | 0.356 | 0.017 | 0.517 |
| retriever | 1.000 | 0.900 | 0.000 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.067 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.000 | 0.994 |
| prompt |  | 0.992 |  | 1.000 |
| quantization | 1.000 | 0.850 | 0.750 | 0.578 |
| retriever | 1.000 | 1.000 | 0.317 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.683 | 0.017 | 0.811 |
| model_swap | 1.000 | 0.558 | 0.017 | 0.889 |
| prompt |  | 0.992 |  | 1.000 |
| quantization | 1.000 | 0.700 | 0.017 | 0.844 |
| retriever | 1.000 | 0.689 | 0.050 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.983 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.828 | 1.000 | 0.806 |
| retriever | 1.000 | 1.000 | 1.000 |  |
