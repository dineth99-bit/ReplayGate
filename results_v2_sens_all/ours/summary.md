# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.003 | 0.001 | -0.008 | -0.008 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.039 | -0.053 | 0.022 | -0.003 | -0.032 | 0.156 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.015 | -0.020 | -0.034 | 0.006 | 0.048 | 0.072 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.162 | 0.187 | 0.096 | 0.091 | -0.004 | -0.013 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.066 | 0.069 | 0.103 | 0.060 | 0.096 | -0.251 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.083 | 0.083 | 0.053 | 0.154 | 0.104 | -0.046 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.024 | -0.027 | -0.016 | 0.027 | -0.003 | -0.142 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.056 | -0.066 | -0.023 | 0.001 | -0.035 | 0.002 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.004 | 0.001 | 0.006 | -0.001 | 0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.002 | 0.006 | -0.011 | -0.018 | -0.023 | -0.015 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.018 | -0.026 | 0.007 | 0.020 | 0.024 | 0.010 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.131 | 0.140 | 0.075 | 0.136 | 0.015 | 0.196 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.075 | 0.087 | 0.021 | 0.063 | -0.014 | 0.023 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.066 | -0.069 | -0.103 | -0.060 | -0.096 | 0.251 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.017 | 0.014 | -0.050 | 0.094 | 0.008 | 0.205 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.005 | 0.006 | 0.001 | 0.010 | -0.010 | -0.016 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.009 | 0.002 | 0.016 | 0.104 | 0.003 | -0.037 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.132 | 0.109 | 0.235 | 0.263 | 0.196 | 0.114 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.041 | 0.046 | 0.022 | 0.014 | 0.018 | 0.037 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.083 | -0.083 | -0.053 | -0.154 | -0.104 | 0.046 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.017 | -0.014 | 0.050 | -0.094 | -0.008 | -0.205 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.042 | 0.044 | 0.033 | 0.036 | 0.044 | 0.032 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.024 | 0.027 | 0.016 | -0.027 | 0.003 | 0.142 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.001 | 0.000 | 0.003 | -0.003 | -0.025 | -0.007 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.038 | -0.052 | 0.028 | -0.007 | -0.035 | 0.168 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.013 | -0.020 | -0.030 | 0.010 | 0.075 | 0.090 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.176 | 0.200 | 0.122 | 0.090 | 0.013 | 0.015 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.072 | 0.072 | 0.105 | 0.087 | 0.113 | -0.230 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.083 | 0.090 | 0.007 | 0.147 | 0.077 | -0.060 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.005 | 0.007 | -0.013 | 0.028 | 0.020 | -0.138 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.042 | -0.050 | -0.025 | -0.005 | -0.003 | 0.003 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.005 | 0.005 | -0.013 | -0.007 | -0.005 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.004 | 0.010 | -0.007 | -0.037 | -0.013 | -0.025 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.018 | -0.025 | 0.013 | -0.005 | 0.020 | 0.015 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.141 | 0.155 | 0.072 | 0.107 | 0.028 | 0.188 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.080 | 0.095 | 0.025 | 0.035 | -0.003 | 0.022 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.072 | -0.072 | -0.105 | -0.087 | -0.113 | 0.230 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.012 | 0.018 | -0.098 | 0.060 | -0.035 | 0.170 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.009 | -0.013 | 0.010 | 0.000 | -0.003 | 0.007 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.018 | 0.013 | 0.033 | 0.102 | 0.022 | -0.070 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.117 | 0.098 | 0.233 | 0.177 | 0.182 | 0.098 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.051 | 0.055 | 0.048 | 0.013 | 0.048 | 0.022 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.083 | -0.090 | -0.007 | -0.147 | -0.077 | 0.060 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.012 | -0.018 | 0.098 | -0.060 | 0.035 | -0.170 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.003 | -0.005 | 0.028 | 0.028 | 0.055 | 0.030 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.005 | -0.007 | 0.013 | -0.028 | -0.020 | 0.138 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.335 | 0.315 | 0.356 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.006 | 0.003 | 0.010 | 2000 |
| t | G0_raw_stale | random | 0.273 | 0.253 | 0.292 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.039 | 0.031 | 0.048 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.035 | 0.028 | 0.045 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.995 | 0.990 | 0.997 | 2000 |
| t | G2_fresh_replay | amplified | 0.032 | 0.025 | 0.041 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.033 | 0.026 | 0.041 | 2000 |
| t | G2_fresh_replay | random | 0.035 | 0.027 | 0.043 | 2000 |
| t | G2_fresh_replay | replay | 0.035 | 0.028 | 0.044 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.030 | 0.024 | 0.039 | 2000 |
| t | G3L_per_language | - | 0.130 | 0.115 | 0.145 | 2000 |
| t | G3_representative | - | 0.036 | 0.029 | 0.045 | 2000 |
| t | G4_stratified | - | 0.013 | 0.009 | 0.019 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.007 | 2000 |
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
| t | G0_raw_stale | amplified | 0.895 | 0.778 | 0.989 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.437 | 0.202 | 0.677 | 10 | 1000 |
| t | G0_raw_stale | random | 0.916 | 0.826 | 0.984 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.676 | 0.458 | 0.878 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.253 | 0.020 | 0.500 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.690 | 0.469 | 0.902 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.669 | 0.465 | 0.853 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.635 | 0.371 | 0.868 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.707 | 0.485 | 0.907 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.241 | 0.033 | 0.492 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.918 | 0.844 | 0.978 | 10 | 1000 |
| t | G3L_per_language | - | 0.999 | 0.997 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.906 | 0.722 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.998 | 0.994 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.926 | 0.844 | 0.981 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.998 | 0.995 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.811 | 0.601 | 0.976 | 9 | 900 |
| t0 | G0_raw_stale | cross_rendered | 0.412 | 0.166 | 0.716 | 9 | 900 |
| t0 | G0_raw_stale | random | 0.909 | 0.787 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | amplified | 0.581 | 0.317 | 0.847 | 9 | 900 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.327 | 0.107 | 0.652 | 9 | 900 |
| t0 | G1_stale_mcnemar | random | 0.744 | 0.490 | 0.990 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G2_fresh_replay | amplified | 0.581 | 0.317 | 0.847 | 9 | 900 |
| t0 | G2_fresh_replay | cross_rendered | 0.327 | 0.107 | 0.652 | 9 | 900 |
| t0 | G2_fresh_replay | random | 0.744 | 0.490 | 0.990 | 9 | 900 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G3L_per_language | - | 0.999 | 0.997 | 1.000 | 9 | 900 |
| t0 | G3_representative | - | 0.888 | 0.737 | 1.000 | 9 | 900 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G4_stratified_anytime | - | 0.943 | 0.870 | 1.000 | 9 | 900 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 9 | 900 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.082 | 0.024 | 0.158 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.323 | 0.147 | 0.508 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.055 | 0.013 | 0.109 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.182 | 0.057 | 0.332 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.415 | 0.202 | 0.641 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.173 | 0.048 | 0.325 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.185 | 0.062 | 0.328 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.205 | 0.053 | 0.381 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.164 | 0.046 | 0.309 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.422 | 0.212 | 0.652 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.123 | 0.040 | 0.243 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.263 | 0.101 | 0.435 | 18 | 1800 |
| population | t | G3_representative | - | 0.053 | 0.000 | 0.156 | 18 | 1800 |
| population | t | G4_stratified | - | 0.173 | 0.023 | 0.339 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.158 | 0.041 | 0.307 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.194 | 0.047 | 0.361 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.168 | 0.071 | 0.291 | 19 | 1900 |
| population | t0 | G0_raw_stale | cross_rendered | 0.279 | 0.106 | 0.485 | 19 | 1900 |
| population | t0 | G0_raw_stale | random | 0.076 | 0.026 | 0.139 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay_fixed | 0.526 | 0.316 | 0.737 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | amplified | 0.203 | 0.064 | 0.367 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.319 | 0.114 | 0.530 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | random | 0.122 | 0.005 | 0.263 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.511 | 0.300 | 0.737 | 19 | 1900 |
| population | t0 | G2_fresh_replay | amplified | 0.203 | 0.064 | 0.367 | 19 | 1900 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.319 | 0.114 | 0.530 | 19 | 1900 |
| population | t0 | G2_fresh_replay | random | 0.122 | 0.005 | 0.263 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.511 | 0.300 | 0.737 | 19 | 1900 |
| population | t0 | G3L_per_language | - | 0.324 | 0.137 | 0.518 | 19 | 1900 |
| population | t0 | G3_representative | - | 0.055 | 0.001 | 0.141 | 19 | 1900 |
| population | t0 | G4_stratified | - | 0.464 | 0.253 | 0.685 | 19 | 1900 |
| population | t0 | G4_stratified_anytime | - | 0.186 | 0.062 | 0.328 | 19 | 1900 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.470 | 0.257 | 0.687 | 19 | 1900 |
| any_language | t | G0_raw_stale | amplified | 0.468 | 0.269 | 0.663 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.747 | 0.581 | 0.898 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.474 | 0.267 | 0.678 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | amplified | 0.623 | 0.424 | 0.812 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.859 | 0.698 | 0.992 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.616 | 0.407 | 0.799 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 18 | 1800 |
| any_language | t | G2_fresh_replay | amplified | 0.626 | 0.433 | 0.809 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.631 | 0.438 | 0.829 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.603 | 0.397 | 0.790 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.864 | 0.712 | 0.988 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.401 | 0.206 | 0.596 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.139 | 0.032 | 0.271 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.496 | 0.274 | 0.718 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.224 | 0.061 | 0.420 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.329 | 0.146 | 0.516 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.201 | 0.054 | 0.378 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | amplified | 0.440 | 0.248 | 0.628 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.771 | 0.589 | 0.926 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | random | 0.463 | 0.265 | 0.661 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.664 | 0.466 | 0.846 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.827 | 0.652 | 0.999 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | random | 0.604 | 0.374 | 0.810 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | amplified | 0.664 | 0.466 | 0.846 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.827 | 0.652 | 0.999 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | random | 0.604 | 0.374 | 0.810 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 17 | 1700 |
| any_language | t0 | G3L_per_language | - | 0.078 | 0.006 | 0.174 | 17 | 1700 |
| any_language | t0 | G3_representative | - | 0.515 | 0.294 | 0.729 | 17 | 1700 |
| any_language | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 17 | 1700 |
| any_language | t0 | G4_stratified_anytime | - | 0.317 | 0.153 | 0.499 | 17 | 1700 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 17 | 1700 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.057 | 0.006 | 0.134 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.530 | 0.272 | 0.780 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.048 | 0.000 | 0.099 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.258 | 0.079 | 0.456 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.719 | 0.448 | 0.948 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.246 | 0.050 | 0.449 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.262 | 0.109 | 0.421 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.300 | 0.073 | 0.543 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.219 | 0.048 | 0.399 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.732 | 0.467 | 0.950 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.089 | 0.020 | 0.169 | 9 | 900 |
| en | t | G3L_per_language | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| en | t | G3_representative | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G4_stratified | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.081 | 0.000 | 0.161 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.002 | 0.000 | 0.006 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.047 | 0.001 | 0.119 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.470 | 0.180 | 0.774 | 7 | 700 |
| en | t0 | G0_raw_stale | random | 0.003 | 0.000 | 0.009 | 7 | 700 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | amplified | 0.259 | 0.054 | 0.509 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.580 | 0.293 | 0.863 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | random | 0.071 | 0.004 | 0.199 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | amplified | 0.259 | 0.054 | 0.509 | 7 | 700 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.580 | 0.293 | 0.863 | 7 | 700 |
| en | t0 | G2_fresh_replay | random | 0.071 | 0.004 | 0.199 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified_anytime | - | 0.016 | 0.000 | 0.047 | 7 | 700 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G0_raw_stale | amplified | 0.236 | 0.014 | 0.492 | 10 | 1000 |
| es | t | G0_raw_stale | cross_rendered | 0.577 | 0.331 | 0.807 | 10 | 1000 |
| es | t | G0_raw_stale | random | 0.217 | 0.016 | 0.486 | 10 | 1000 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | amplified | 0.383 | 0.145 | 0.631 | 10 | 1000 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.747 | 0.499 | 0.974 | 10 | 1000 |
| es | t | G1_stale_mcnemar | random | 0.353 | 0.114 | 0.593 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G2_fresh_replay | amplified | 0.377 | 0.156 | 0.613 | 10 | 1000 |
| es | t | G2_fresh_replay | cross_rendered | 0.373 | 0.133 | 0.625 | 10 | 1000 |
| es | t | G2_fresh_replay | random | 0.325 | 0.113 | 0.562 | 10 | 1000 |
| es | t | G2_fresh_replay | replay | 0.759 | 0.505 | 0.970 | 10 | 1000 |
| es | t | G2_fresh_replay | replay_fixed | 0.257 | 0.074 | 0.473 | 10 | 1000 |
| es | t | G3L_per_language | - | 0.047 | 0.000 | 0.139 | 10 | 1000 |
| es | t | G3_representative | - | 0.201 | 0.002 | 0.497 | 10 | 1000 |
| es | t | G4_stratified | - | 0.097 | 0.001 | 0.286 | 10 | 1000 |
| es | t | G4_stratified_anytime | - | 0.160 | 0.020 | 0.362 | 10 | 1000 |
| es | t | G4_stratified_fixed_alpha | - | 0.078 | 0.001 | 0.228 | 10 | 1000 |
| es | t0 | G0_raw_stale | amplified | 0.264 | 0.057 | 0.501 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.647 | 0.359 | 0.890 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.292 | 0.080 | 0.550 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.474 | 0.199 | 0.732 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.706 | 0.410 | 0.997 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.432 | 0.150 | 0.714 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.474 | 0.199 | 0.732 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.706 | 0.410 | 0.997 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.432 | 0.150 | 0.714 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.016 | 0.000 | 0.043 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.325 | 0.090 | 0.605 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.204 | 0.054 | 0.400 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G0_raw_stale | amplified | 0.273 | 0.074 | 0.499 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.566 | 0.321 | 0.795 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.234 | 0.041 | 0.478 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.427 | 0.154 | 0.691 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.747 | 0.500 | 0.978 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.367 | 0.118 | 0.624 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.442 | 0.207 | 0.692 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.384 | 0.135 | 0.649 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.363 | 0.121 | 0.628 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.771 | 0.517 | 0.968 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.253 | 0.068 | 0.480 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.055 | 0.000 | 0.161 | 10 | 1000 |
| zh | t | G3_representative | - | 0.294 | 0.090 | 0.586 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.103 | 0.000 | 0.291 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.151 | 0.003 | 0.361 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.089 | 0.000 | 0.258 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.274 | 0.067 | 0.506 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.613 | 0.341 | 0.860 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.227 | 0.056 | 0.430 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.520 | 0.265 | 0.764 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.706 | 0.413 | 0.998 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.382 | 0.103 | 0.672 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.520 | 0.265 | 0.764 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.706 | 0.413 | 0.998 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.382 | 0.103 | 0.672 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.063 | 0.000 | 0.162 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.276 | 0.070 | 0.517 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.230 | 0.021 | 0.505 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.340 | 0.075 | 0.643 | 6 | 600 |
| hi | t | G0_raw_stale | cross_rendered | 0.638 | 0.347 | 0.880 | 6 | 600 |
| hi | t | G0_raw_stale | random | 0.333 | 0.013 | 0.680 | 6 | 600 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | amplified | 0.543 | 0.232 | 0.860 | 6 | 600 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.830 | 0.512 | 0.998 | 6 | 600 |
| hi | t | G1_stale_mcnemar | random | 0.462 | 0.140 | 0.828 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G2_fresh_replay | amplified | 0.520 | 0.212 | 0.842 | 6 | 600 |
| hi | t | G2_fresh_replay | cross_rendered | 0.382 | 0.058 | 0.750 | 6 | 600 |
| hi | t | G2_fresh_replay | random | 0.442 | 0.120 | 0.827 | 6 | 600 |
| hi | t | G2_fresh_replay | replay | 0.780 | 0.450 | 1.000 | 6 | 600 |
| hi | t | G2_fresh_replay | replay_fixed | 0.288 | 0.077 | 0.577 | 6 | 600 |
| hi | t | G3L_per_language | - | 0.095 | 0.002 | 0.250 | 6 | 600 |
| hi | t | G3_representative | - | 0.337 | 0.003 | 0.673 | 6 | 600 |
| hi | t | G4_stratified | - | 0.180 | 0.003 | 0.477 | 6 | 600 |
| hi | t | G4_stratified_anytime | - | 0.337 | 0.033 | 0.673 | 6 | 600 |
| hi | t | G4_stratified_fixed_alpha | - | 0.163 | 0.002 | 0.448 | 6 | 600 |
| hi | t0 | G0_raw_stale | amplified | 0.276 | 0.081 | 0.512 | 9 | 900 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.688 | 0.420 | 0.913 | 9 | 900 |
| hi | t0 | G0_raw_stale | random | 0.318 | 0.093 | 0.584 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.569 | 0.304 | 0.819 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.781 | 0.454 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | random | 0.481 | 0.212 | 0.776 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | amplified | 0.569 | 0.304 | 0.819 | 9 | 900 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.781 | 0.454 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | random | 0.481 | 0.212 | 0.776 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G3L_per_language | - | 0.022 | 0.002 | 0.052 | 9 | 900 |
| hi | t0 | G3_representative | - | 0.361 | 0.100 | 0.667 | 9 | 900 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G4_stratified_anytime | - | 0.292 | 0.082 | 0.530 | 9 | 900 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t | G0_raw_stale | amplified | 0.409 | 0.148 | 0.653 | 11 | 1100 |
| sw | t | G0_raw_stale | cross_rendered | 0.736 | 0.493 | 0.929 | 11 | 1100 |
| sw | t | G0_raw_stale | random | 0.440 | 0.186 | 0.681 | 11 | 1100 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | amplified | 0.550 | 0.291 | 0.779 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.817 | 0.556 | 0.995 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | random | 0.626 | 0.376 | 0.837 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G2_fresh_replay | amplified | 0.566 | 0.310 | 0.789 | 11 | 1100 |
| sw | t | G2_fresh_replay | cross_rendered | 0.665 | 0.400 | 0.895 | 11 | 1100 |
| sw | t | G2_fresh_replay | random | 0.615 | 0.356 | 0.834 | 11 | 1100 |
| sw | t | G2_fresh_replay | replay | 0.866 | 0.670 | 1.000 | 11 | 1100 |
| sw | t | G2_fresh_replay | replay_fixed | 0.287 | 0.065 | 0.535 | 11 | 1100 |
| sw | t | G3L_per_language | - | 0.094 | 0.000 | 0.263 | 11 | 1100 |
| sw | t | G3_representative | - | 0.449 | 0.176 | 0.720 | 11 | 1100 |
| sw | t | G4_stratified | - | 0.107 | 0.002 | 0.287 | 11 | 1100 |
| sw | t | G4_stratified_anytime | - | 0.242 | 0.065 | 0.447 | 11 | 1100 |
| sw | t | G4_stratified_fixed_alpha | - | 0.102 | 0.003 | 0.280 | 11 | 1100 |
| sw | t0 | G0_raw_stale | amplified | 0.424 | 0.173 | 0.655 | 11 | 1100 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.790 | 0.535 | 0.978 | 11 | 1100 |
| sw | t0 | G0_raw_stale | random | 0.555 | 0.285 | 0.796 | 11 | 1100 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.626 | 0.365 | 0.855 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.820 | 0.554 | 0.999 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | random | 0.672 | 0.399 | 0.902 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | amplified | 0.626 | 0.365 | 0.855 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.820 | 0.554 | 0.999 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | random | 0.672 | 0.399 | 0.902 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t0 | G3L_per_language | - | 0.073 | 0.000 | 0.187 | 11 | 1100 |
| sw | t0 | G3_representative | - | 0.595 | 0.322 | 0.859 | 11 | 1100 |
| sw | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t0 | G4_stratified_anytime | - | 0.334 | 0.114 | 0.564 | 11 | 1100 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.118 | 0.556 | 0.259 | 0.736 | False | 0.548 | 0.263 |
| t | qwen3-8b | qwen3-8b-q8 | 0.122 | 0.586 | 0.266 | 0.788 | False | 0.583 | 0.264 |
| t | qwen3-8b | qwen3-8b-q4 | 0.068 | 0.529 | 0.211 | 0.598 | False | 0.529 | 0.213 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.090 | 0.640 | 0.177 | 0.760 | False | 0.641 | 0.180 |
| t | qwen3-8b | qwen3-8b-k2 | 0.267 | 0.870 | 0.164 | 0.948 | False | 0.869 | 0.173 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.182 | 0.778 | 0.181 | 0.845 | False | 0.779 | 0.180 |
| t | qwen3-8b | llama31-8b-bf16 | 0.186 | 0.543 | 0.314 | 0.719 | False | 0.537 | 0.320 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.084 | 0.497 | 0.178 | 0.681 | False | 0.483 | 0.176 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.047 | 0.442 | 0.157 | 0.580 | False | 0.452 | 0.165 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.182 | 0.778 | 0.168 | 0.845 | False | 0.784 | 0.166 |
| t | gemma3-12b | gemma3-12b-q8 | 0.182 | 0.731 | 0.165 | 0.831 | False | 0.737 | 0.164 |
| t | gemma3-12b | gemma3-12b-q4 | 0.182 | 0.730 | 0.162 | 0.834 | False | 0.729 | 0.162 |
| t | gemma3-12b | gemma3-12b-qat | 0.160 | 0.727 | 0.157 | 0.799 | False | 0.725 | 0.160 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.305 | 0.840 | 0.221 | 0.939 | False | 0.842 | 0.223 |
| t | gemma3-12b | gemma3-12b-k2 | 0.259 | 0.907 | 0.098 | 0.947 | False | 0.908 | 0.101 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.118 | 0.556 | 0.145 | 0.736 | False | 0.558 | 0.143 |
| t | gemma3-12b | llama31-8b-bf16 | 0.186 | 0.543 | 0.279 | 0.719 | False | 0.546 | 0.286 |
| t | llama31-8b | llama31-8b-bf16 | 0.186 | 0.543 | 0.205 | 0.719 | False | 0.545 | 0.202 |
| t | llama31-8b | llama31-8b-q8 | 0.191 | 0.540 | 0.240 | 0.679 | False | 0.540 | 0.239 |
| t | llama31-8b | llama31-8b-q4 | 0.184 | 0.541 | 0.239 | 0.703 | False | 0.537 | 0.238 |
| t | llama31-8b | llama32-3b-bf16 | 0.335 | 0.687 | 0.521 | 0.803 | False | 0.694 | 0.530 |
| t | llama31-8b | llama31-8b-k2 | 0.229 | 0.738 | 0.177 | 0.860 | False | 0.735 | 0.179 |
| t | llama31-8b | qwen3-8b-bf16 | 0.118 | 0.556 | 0.099 | 0.736 | False | 0.563 | 0.096 |
| t | llama31-8b | gemma3-12b-bf16 | 0.182 | 0.778 | 0.102 | 0.845 | False | 0.777 | 0.104 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.084 | 0.497 | 0.185 | 0.681 | False | 0.496 | 0.185 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.118 | 0.584 | 0.255 | 0.727 | False | 0.585 | 0.251 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.118 | 0.556 | 0.213 | 0.736 | False | 0.560 | 0.211 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.096 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.095 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.058 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.083 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.272 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.101 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.054 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.171 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.150 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.309 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.248 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.096 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.198 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.296 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.231 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.096 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.101 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.104 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.096 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.186 | 0.161 | 0.215 | 800 | 0.034 | 0.029 | 0.039 | 4826 | 0.348 | 575.695 |
| t | G2_fresh_replay | replay_fixed | 0.210 | 0.183 | 0.240 | 800 | 0.040 | 0.035 | 0.046 | 4826 | 0.889 | 483.890 |
| t | G3L_per_language | - | 0.547 | 0.513 | 0.582 | 800 | 0.139 | 0.129 | 0.149 | 4826 | 0.998 | 4000.000 |
| t | G3_representative | - | 0.212 | 0.186 | 0.242 | 800 | 0.040 | 0.035 | 0.046 | 4826 | 0.946 | 4000.000 |
| t | G4_stratified | - | 0.007 | 0.003 | 0.016 | 800 | 0.001 | 0.001 | 0.003 | 4826 | 0.866 | 4302.555 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4826 | 0.700 | 3654.379 |
| t | G4_stratified_fixed_alpha | - | 0.156 | 0.133 | 0.183 | 800 | 0.028 | 0.024 | 0.033 | 4826 | 0.994 | 4247.264 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.036 | 453.002 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.924 | 263.202 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.987 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.951 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.910 | 4170.335 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.727 | 3602.212 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4745 | 0.974 | 4133.668 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.087 | 0.125 | 0.486 | 0.997 | 19 |
| t | replay | 100 | 99.997 | 0.061 | 0.114 | 0.451 | 0.994 | 19 |
| t | replay | 200 | 163.651 | 0.048 | 0.114 | 0.424 | 1.000 | 19 |
| t | replay | 400 | 182.996 | 0.047 | 0.108 | 0.410 | 1.000 | 19 |
| t | replay | 800 | 234.452 | 0.041 | 0.110 | 0.423 | 1.000 | 19 |
| t | replay | 1600 | 310.721 | 0.036 | 0.110 | 0.431 | 0.997 | 19 |
| t | replay_fixed | 50 | 49.999 | 0.079 | 0.126 | 0.226 | 1.000 | 19 |
| t | replay_fixed | 100 | 87.090 | 0.060 | 0.123 | 0.143 |  | 19 |
| t | replay_fixed | 200 | 134.505 | 0.055 | 0.120 | 0.138 |  | 19 |
| t | replay_fixed | 400 | 153.152 | 0.052 | 0.120 | 0.119 |  | 19 |
| t | replay_fixed | 800 | 200.591 | 0.043 | 0.120 | 0.131 |  | 19 |
| t | replay_fixed | 1600 | 270.818 | 0.039 | 0.123 | 0.160 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.059 | 0.439 | 0.474 | 1.000 | 19 |
| t0 | replay | 100 | 98.593 | 0.036 | 0.441 | 0.474 | 1.000 | 19 |
| t0 | replay | 200 | 137.193 | 0.028 | 0.441 | 0.474 | 1.000 | 19 |
| t0 | replay | 400 | 147.441 | 0.026 | 0.440 | 0.474 | 1.000 | 19 |
| t0 | replay | 800 | 193.335 | 0.021 | 0.438 | 0.474 | 1.000 | 19 |
| t0 | replay | 1600 | 249.264 | 0.016 | 0.433 | 0.474 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 49.464 | 0.061 | 0.378 | 0.482 |  | 19 |
| t0 | replay_fixed | 100 | 79.543 | 0.051 | 0.376 | 0.506 |  | 19 |
| t0 | replay_fixed | 200 | 119.793 | 0.045 | 0.376 | 0.504 |  | 19 |
| t0 | replay_fixed | 400 | 127.329 | 0.042 | 0.374 | 0.517 |  | 19 |
| t0 | replay_fixed | 800 | 168.612 | 0.035 | 0.371 | 0.526 |  | 19 |
| t0 | replay_fixed | 1600 | 218.977 | 0.030 | 0.368 | 0.526 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.804 | 0.559 | 0.978 | 9 | 600 | 0.278 |
| t | 0.500 | G2_fresh_replay | hi | 0.761 | 0.428 | 1.000 | 6 | 360 | 0.278 |
| t | 0.500 | G2_fresh_replay | sw | 0.833 | 0.604 | 1.000 | 9 | 660 | 0.278 |
| t | 0.500 | G2_fresh_replay | zh | 0.809 | 0.559 | 0.994 | 9 | 600 | 0.278 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.045 | 0.002 | 0.125 | 9 | 600 | 0.278 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.122 | 0.000 | 0.356 | 6 | 360 | 0.278 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.043 | 0.000 | 0.117 | 9 | 660 | 0.278 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.106 | 0.000 | 0.298 | 9 | 600 | 0.278 |
| t | 0.700 | G2_fresh_replay | es | 0.781 | 0.541 | 0.965 | 9 | 600 | 0.358 |
| t | 0.700 | G2_fresh_replay | hi | 0.781 | 0.447 | 1.000 | 6 | 360 | 0.358 |
| t | 0.700 | G2_fresh_replay | sw | 0.839 | 0.616 | 1.000 | 9 | 660 | 0.358 |
| t | 0.700 | G2_fresh_replay | zh | 0.793 | 0.548 | 0.989 | 9 | 600 | 0.358 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.047 | 0.000 | 0.138 | 9 | 600 | 0.358 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.133 | 0.000 | 0.400 | 6 | 360 | 0.358 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.039 | 0.000 | 0.113 | 9 | 660 | 0.358 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.094 | 0.000 | 0.272 | 9 | 600 | 0.358 |
| t | 0.900 | G2_fresh_replay | es | 0.744 | 0.467 | 0.967 | 9 | 600 | 0.581 |
| t | 0.900 | G2_fresh_replay | hi | 0.794 | 0.461 | 1.000 | 6 | 360 | 0.581 |
| t | 0.900 | G2_fresh_replay | sw | 0.843 | 0.615 | 0.993 | 9 | 660 | 0.581 |
| t | 0.900 | G2_fresh_replay | zh | 0.761 | 0.470 | 0.989 | 9 | 600 | 0.581 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.055 | 0.002 | 0.156 | 9 | 600 | 0.581 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.142 | 0.000 | 0.408 | 6 | 360 | 0.581 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.046 | 0.004 | 0.117 | 9 | 660 | 0.581 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.122 | 0.000 | 0.330 | 9 | 600 | 0.581 |
| t | 0.970 | G2_fresh_replay | es | 0.711 | 0.439 | 0.935 | 9 | 600 | 0.814 |
| t | 0.970 | G2_fresh_replay | hi | 0.794 | 0.478 | 1.000 | 6 | 360 | 0.814 |
| t | 0.970 | G2_fresh_replay | sw | 0.822 | 0.611 | 0.975 | 9 | 660 | 0.814 |
| t | 0.970 | G2_fresh_replay | zh | 0.733 | 0.455 | 0.963 | 9 | 600 | 0.814 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.053 | 0.004 | 0.144 | 9 | 600 | 0.814 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.208 | 0.006 | 0.475 | 6 | 360 | 0.814 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.090 | 0.007 | 0.196 | 9 | 660 | 0.814 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.115 | 0.000 | 0.315 | 9 | 600 | 0.814 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.238 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.238 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.238 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.238 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.238 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.238 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 660 | 0.238 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.238 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.297 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.297 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.297 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.297 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.297 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.297 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 660 | 0.297 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.297 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.502 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.502 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.502 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.502 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.502 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.502 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 660 | 0.502 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.502 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.755 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.755 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.755 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.755 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.035 | 0.000 | 0.094 | 9 | 600 | 0.755 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.033 | 0.000 | 0.100 | 8 | 540 | 0.755 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.035 | 0.000 | 0.094 | 9 | 660 | 0.755 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.091 | 0.000 | 0.213 | 9 | 600 | 0.755 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.033 | 0.000 | 0.072 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | es | 0.193 | 0.028 | 0.429 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | hi | 0.358 | 0.025 | 0.692 | 6 | 240 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | sw | 0.429 | 0.148 | 0.718 | 9 | 440 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 1000 |  | zh | 0.287 | 0.050 | 0.556 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | sw | 0.396 | 0.111 | 0.693 | 9 | 440 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | zh | 0.269 | 0.000 | 0.542 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | sw | 0.382 | 0.111 | 0.666 | 9 | 440 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | zh | 0.263 | 0.000 | 0.542 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | sw | 0.388 | 0.111 | 0.682 | 9 | 440 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | zh | 0.268 | 0.000 | 0.556 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.017 | 0.000 | 0.039 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.153 | 0.017 | 0.339 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.208 | 0.008 | 0.533 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.193 | 0.042 | 0.374 | 9 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.210 | 0.006 | 0.449 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.058 | 0.000 | 0.142 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.144 | 0.033 | 0.275 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.258 | 0.033 | 0.554 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.155 | 0.061 | 0.252 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.217 | 0.008 | 0.445 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.053 | 0.000 | 0.125 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.107 | 0.025 | 0.218 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.225 | 0.033 | 0.529 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.114 | 0.028 | 0.197 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.164 | 0.000 | 0.381 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.092 | 0.003 | 0.214 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.196 | 0.000 | 0.529 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.104 | 0.019 | 0.197 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.158 | 0.000 | 0.375 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.054 | 0.000 | 0.157 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.158 | 0.000 | 0.433 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.054 | 0.000 | 0.128 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.125 | 0.000 | 0.342 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.014 | 0.000 | 0.033 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.062 | 0.006 | 0.162 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.158 | 0.008 | 0.433 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.059 | 0.008 | 0.133 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.114 | 0.000 | 0.325 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.043 | 0.000 | 0.124 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.167 | 0.000 | 0.467 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.050 | 0.000 | 0.122 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.117 | 0.000 | 0.322 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.033 | 0.000 | 0.100 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.113 | 0.000 | 0.329 | 6 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.040 | 0.000 | 0.114 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.092 | 0.000 | 0.275 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.028 | 0.000 | 0.083 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.079 | 0.000 | 0.237 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.035 | 0.000 | 0.106 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.086 | 0.000 | 0.258 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.024 | 0.000 | 0.071 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.108 | 0.000 | 0.308 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.042 | 0.000 | 0.114 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.083 | 0.000 | 0.250 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.019 | 0.000 | 0.058 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.046 | 0.000 | 0.138 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.037 | 0.000 | 0.111 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.047 | 0.000 | 0.142 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.029 | 0.000 | 0.087 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.035 | 0.000 | 0.106 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.033 | 0.000 | 0.100 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.331 | 0.108 | 0.606 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.372 | 0.122 | 0.678 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.533 | 0.219 | 0.850 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.318 | 0.056 | 0.587 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.319 | 0.094 | 0.592 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.359 | 0.106 | 0.656 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.513 | 0.217 | 0.816 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.287 | 0.047 | 0.540 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.267 | 0.056 | 0.539 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.300 | 0.062 | 0.588 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.467 | 0.188 | 0.761 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.211 | 0.017 | 0.464 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.256 | 0.056 | 0.531 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.287 | 0.061 | 0.569 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.442 | 0.152 | 0.750 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.169 | 0.008 | 0.367 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.003 | 0.000 | 0.008 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.337 | 0.310 | 0.219 | 0.203 | 0.287 |
| es | 0.159 | 0.153 | 0.192 | 0.097 | 0.150 |
| hi | 0.293 | 0.273 | 0.486 | 0.136 | 0.272 |
| sw | 0.046 | 0.140 | 0.011 | 0.112 | 0.007 |
| zh | 0.381 | 0.330 | 0.258 | 0.150 | 0.402 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.357 | 0.598 | 0.742 | 0.605 | 0.770 |
| es | 0.383 | 0.150 | 0.228 | 0.068 | 0.660 |
| hi | 0.748 | 0.553 | 0.481 | 0.492 | 0.838 |
| sw | 0.811 | 0.535 | 0.794 | 0.118 | 0.785 |
| zh | 0.381 | 0.342 | 0.250 | 0.045 | 0.393 |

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
| en | 0.000 | 0.500 | 0.333 | 0.455 | 0.200 |
| es | 0.429 | 0.000 | 0.333 | 0.000 | 0.300 |
| hi | 0.857 | 0.500 | 0.000 | 0.273 | 0.600 |
| sw | 1.000 | 0.400 | 0.556 | 0.000 | 0.400 |
| zh | 0.429 | 0.200 | 0.111 | 0.000 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.761 | 0.917 | 0.800 |
| model_swap | 1.000 | 0.892 |  | 0.806 |
| prompt |  | 0.833 |  | 1.000 |
| quantization | 0.833 | 0.633 |  | 0.872 |
| retriever | 1.000 | 0.722 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.944 | 1.000 | 0.844 |
| model_swap | 1.000 | 0.967 |  | 0.961 |
| prompt |  | 0.992 |  | 1.000 |
| quantization | 0.767 | 0.761 |  | 0.722 |
| retriever | 1.000 | 0.906 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.639 | 0.450 | 0.783 |
| model_swap | 1.000 | 0.500 |  | 0.783 |
| prompt |  | 0.908 |  | 1.000 |
| quantization | 0.833 | 0.589 |  | 0.828 |
| retriever | 1.000 | 0.600 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.844 | 0.800 | 0.972 |
| model_swap | 0.992 | 0.817 |  | 0.944 |
| prompt |  | 0.675 |  | 1.000 |
| quantization | 0.733 | 0.283 |  | 0.511 |
| retriever | 1.000 | 0.922 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.417 | 0.450 | 0.911 |
| model_swap | 1.000 | 0.675 | 0.017 | 0.744 |
| prompt |  | 0.800 |  | 1.000 |
| quantization | 0.975 | 0.189 | 0.017 | 0.594 |
| retriever | 1.000 | 0.678 | 0.033 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.350 | 1.000 |
| model_swap | 1.000 | 0.992 | 0.000 | 0.994 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 0.992 | 0.750 | 0.200 | 0.561 |
| retriever | 1.000 | 1.000 | 0.600 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.683 | 0.183 | 0.878 |
| model_swap | 1.000 | 0.517 | 0.050 | 0.822 |
| prompt |  | 0.992 |  | 1.000 |
| quantization | 1.000 | 0.661 | 0.083 | 0.856 |
| retriever | 1.000 | 0.644 | 0.117 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.944 | 1.000 | 0.922 |
| retriever | 1.000 | 1.000 | 1.000 |  |
