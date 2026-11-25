# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_sw |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.003 | 0.001 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.039 | -0.053 | 0.022 | -0.003 | 0.177 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.017 | -0.020 | -0.034 | 0.006 | 0.135 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.169 | 0.187 | 0.096 | 0.091 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.066 | 0.069 | 0.103 | 0.062 | -0.186 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.083 | 0.083 | 0.053 | 0.153 | 0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.024 | -0.027 | -0.016 | 0.027 | -0.118 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.057 | -0.066 | -0.023 | 0.001 | 0.000 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.004 | 0.004 | 0.001 | 0.007 | 0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.003 | 0.006 | -0.011 | -0.018 | -0.020 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.020 | -0.026 | 0.007 | 0.020 | 0.016 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.136 | 0.140 | 0.075 | 0.134 | 0.196 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.079 | 0.087 | 0.021 | 0.063 | 0.024 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.066 | -0.069 | -0.103 | -0.062 | 0.186 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.017 | 0.014 | -0.050 | 0.091 | 0.198 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.006 | 0.006 | 0.001 | 0.014 | -0.007 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.006 | 0.002 | 0.016 | 0.063 | -0.037 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.128 | 0.109 | 0.235 | 0.251 | 0.103 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.042 | 0.046 | 0.022 | 0.014 | 0.043 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.083 | -0.083 | -0.053 | -0.153 | -0.012 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.017 | -0.014 | 0.050 | -0.091 | -0.198 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.042 | 0.044 | 0.033 | 0.036 | 0.039 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.024 | 0.027 | 0.016 | -0.027 | 0.118 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.000 | 0.000 | 0.003 | -0.003 | -0.005 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.037 | -0.052 | 0.028 | -0.007 | 0.255 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.014 | -0.020 | -0.030 | 0.010 | 0.195 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.183 | 0.200 | 0.122 | 0.090 | 0.015 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.072 | 0.072 | 0.105 | 0.090 | -0.120 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.086 | 0.090 | 0.007 | 0.147 | 0.045 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.005 | 0.007 | -0.013 | 0.028 | -0.083 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.044 | -0.050 | -0.025 | -0.005 | 0.010 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.004 | 0.005 | 0.005 | -0.013 | -0.005 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.005 | 0.010 | -0.007 | -0.037 | -0.033 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.019 | -0.025 | 0.013 | -0.005 | 0.030 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.146 | 0.155 | 0.072 | 0.105 | 0.182 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.084 | 0.095 | 0.025 | 0.035 | 0.022 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.072 | -0.072 | -0.105 | -0.090 | 0.120 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.013 | 0.018 | -0.098 | 0.058 | 0.165 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.009 | -0.013 | 0.010 | 0.000 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.014 | 0.013 | 0.033 | 0.045 | -0.072 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.111 | 0.098 | 0.233 | 0.145 | 0.070 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.051 | 0.055 | 0.048 | 0.013 | 0.022 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.086 | -0.090 | -0.007 | -0.147 | -0.045 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.013 | -0.018 | 0.098 | -0.058 | -0.165 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.001 | -0.005 | 0.028 | 0.028 | 0.055 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.005 | -0.007 | 0.013 | -0.028 | 0.083 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.326 | 0.305 | 0.346 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.002 | 0.001 | 0.004 | 2000 |
| t | G0_raw_stale | random | 0.288 | 0.269 | 0.308 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.036 | 0.029 | 0.046 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.030 | 0.024 | 0.039 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.971 | 0.962 | 0.977 | 2000 |
| t | G2_fresh_replay | amplified | 0.034 | 0.026 | 0.042 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.037 | 0.030 | 0.047 | 2000 |
| t | G2_fresh_replay | random | 0.029 | 0.023 | 0.038 | 2000 |
| t | G2_fresh_replay | replay | 0.036 | 0.029 | 0.046 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.026 | 0.020 | 0.034 | 2000 |
| t | G3L_per_language | - | 0.102 | 0.090 | 0.117 | 2000 |
| t | G3_representative | - | 0.041 | 0.033 | 0.051 | 2000 |
| t | G4_stratified | - | 0.011 | 0.007 | 0.016 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.006 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.024 | 0.018 | 0.032 | 2000 |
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
| t | G0_raw_stale | amplified | 0.944 | 0.874 | 0.996 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.380 | 0.138 | 0.657 | 10 | 1000 |
| t | G0_raw_stale | random | 0.930 | 0.856 | 0.985 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.725 | 0.500 | 0.932 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.271 | 0.005 | 0.552 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.708 | 0.500 | 0.904 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.756 | 0.544 | 0.945 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.619 | 0.363 | 0.858 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.723 | 0.521 | 0.914 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.250 | 0.037 | 0.511 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.904 | 0.812 | 0.985 | 10 | 1000 |
| t | G3L_per_language | - | 0.998 | 0.995 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.904 | 0.714 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.996 | 0.989 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.935 | 0.859 | 0.983 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.998 | 0.995 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.848 | 0.630 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | cross_rendered | 0.337 | 0.111 | 0.669 | 9 | 900 |
| t0 | G0_raw_stale | random | 0.900 | 0.752 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | amplified | 0.691 | 0.414 | 0.937 | 9 | 900 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.331 | 0.109 | 0.662 | 9 | 900 |
| t0 | G1_stale_mcnemar | random | 0.731 | 0.456 | 0.992 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G2_fresh_replay | amplified | 0.691 | 0.414 | 0.937 | 9 | 900 |
| t0 | G2_fresh_replay | cross_rendered | 0.331 | 0.109 | 0.662 | 9 | 900 |
| t0 | G2_fresh_replay | random | 0.731 | 0.456 | 0.992 | 9 | 900 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G3L_per_language | - | 0.976 | 0.927 | 1.000 | 9 | 900 |
| t0 | G3_representative | - | 0.880 | 0.704 | 1.000 | 9 | 900 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G4_stratified_anytime | - | 0.882 | 0.687 | 1.000 | 9 | 900 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 9 | 900 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.045 | 0.012 | 0.087 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.344 | 0.147 | 0.559 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.046 | 0.012 | 0.095 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.153 | 0.029 | 0.303 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.405 | 0.188 | 0.626 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.162 | 0.045 | 0.305 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.434 | 0.212 | 0.656 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.137 | 0.023 | 0.279 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.214 | 0.061 | 0.390 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.154 | 0.041 | 0.294 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.417 | 0.204 | 0.653 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.138 | 0.051 | 0.260 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.261 | 0.093 | 0.442 | 18 | 1800 |
| population | t | G3_representative | - | 0.055 | 0.000 | 0.163 | 18 | 1800 |
| population | t | G4_stratified | - | 0.190 | 0.040 | 0.358 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.184 | 0.054 | 0.344 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.198 | 0.048 | 0.367 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.158 | 0.056 | 0.277 | 19 | 1900 |
| population | t0 | G0_raw_stale | cross_rendered | 0.314 | 0.105 | 0.525 | 19 | 1900 |
| population | t0 | G0_raw_stale | random | 0.066 | 0.013 | 0.134 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay_fixed | 0.526 | 0.316 | 0.737 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | amplified | 0.149 | 0.023 | 0.305 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.317 | 0.108 | 0.528 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | random | 0.128 | 0.003 | 0.281 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.480 | 0.263 | 0.705 | 19 | 1900 |
| population | t0 | G2_fresh_replay | amplified | 0.149 | 0.023 | 0.305 | 19 | 1900 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.317 | 0.108 | 0.528 | 19 | 1900 |
| population | t0 | G2_fresh_replay | random | 0.128 | 0.003 | 0.281 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.480 | 0.263 | 0.705 | 19 | 1900 |
| population | t0 | G3L_per_language | - | 0.303 | 0.121 | 0.492 | 19 | 1900 |
| population | t0 | G3_representative | - | 0.060 | 0.001 | 0.146 | 19 | 1900 |
| population | t0 | G4_stratified | - | 0.429 | 0.213 | 0.646 | 19 | 1900 |
| population | t0 | G4_stratified_anytime | - | 0.237 | 0.079 | 0.395 | 19 | 1900 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.435 | 0.213 | 0.659 | 19 | 1900 |
| any_language | t | G0_raw_stale | amplified | 0.371 | 0.165 | 0.589 | 17 | 1700 |
| any_language | t | G0_raw_stale | cross_rendered | 0.718 | 0.516 | 0.902 | 17 | 1700 |
| any_language | t | G0_raw_stale | random | 0.383 | 0.183 | 0.597 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G0_raw_stale | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | amplified | 0.515 | 0.296 | 0.725 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.782 | 0.599 | 0.952 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | random | 0.525 | 0.312 | 0.726 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.059 | 0.000 | 0.178 | 17 | 1700 |
| any_language | t | G2_fresh_replay | amplified | 0.495 | 0.276 | 0.705 | 17 | 1700 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.561 | 0.355 | 0.766 | 17 | 1700 |
| any_language | t | G2_fresh_replay | random | 0.514 | 0.306 | 0.715 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay | 0.794 | 0.618 | 0.949 | 17 | 1700 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.315 | 0.140 | 0.492 | 17 | 1700 |
| any_language | t | G3L_per_language | - | 0.068 | 0.002 | 0.158 | 17 | 1700 |
| any_language | t | G3_representative | - | 0.407 | 0.175 | 0.640 | 17 | 1700 |
| any_language | t | G4_stratified | - | 0.126 | 0.009 | 0.269 | 17 | 1700 |
| any_language | t | G4_stratified_anytime | - | 0.212 | 0.076 | 0.372 | 17 | 1700 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.112 | 0.005 | 0.253 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | amplified | 0.383 | 0.199 | 0.582 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.776 | 0.555 | 0.943 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | random | 0.459 | 0.253 | 0.663 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.056 | 0.000 | 0.167 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.574 | 0.369 | 0.782 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.779 | 0.559 | 0.944 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | random | 0.578 | 0.353 | 0.796 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.058 | 0.000 | 0.171 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | amplified | 0.574 | 0.369 | 0.782 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.779 | 0.559 | 0.944 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | random | 0.578 | 0.353 | 0.796 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.058 | 0.000 | 0.171 | 18 | 1800 |
| any_language | t0 | G3L_per_language | - | 0.086 | 0.017 | 0.178 | 18 | 1800 |
| any_language | t0 | G3_representative | - | 0.492 | 0.274 | 0.706 | 18 | 1800 |
| any_language | t0 | G4_stratified | - | 0.077 | 0.000 | 0.208 | 18 | 1800 |
| any_language | t0 | G4_stratified_anytime | - | 0.304 | 0.141 | 0.489 | 18 | 1800 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.068 | 0.000 | 0.192 | 18 | 1800 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.036 | 0.000 | 0.093 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.603 | 0.296 | 0.874 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.037 | 0.007 | 0.069 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.206 | 0.030 | 0.410 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.700 | 0.402 | 0.913 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.223 | 0.056 | 0.396 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.168 | 0.023 | 0.337 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.323 | 0.082 | 0.570 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.200 | 0.047 | 0.363 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.722 | 0.443 | 0.954 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.106 | 0.014 | 0.204 | 9 | 900 |
| en | t | G3L_per_language | - | 0.002 | 0.000 | 0.006 | 9 | 900 |
| en | t | G3_representative | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| en | t | G4_stratified | - | 0.004 | 0.000 | 0.011 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.072 | 0.000 | 0.144 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.002 | 0.000 | 0.006 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.003 | 0.000 | 0.009 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.567 | 0.280 | 0.856 | 7 | 700 |
| en | t0 | G0_raw_stale | random | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | amplified | 0.116 | 0.006 | 0.284 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.574 | 0.286 | 0.860 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | random | 0.067 | 0.001 | 0.193 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | amplified | 0.116 | 0.006 | 0.284 | 7 | 700 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.574 | 0.286 | 0.860 | 7 | 700 |
| en | t0 | G2_fresh_replay | random | 0.067 | 0.001 | 0.193 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified_anytime | - | 0.013 | 0.000 | 0.039 | 7 | 700 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G0_raw_stale | amplified | 0.219 | 0.012 | 0.471 | 10 | 1000 |
| es | t | G0_raw_stale | cross_rendered | 0.643 | 0.365 | 0.886 | 10 | 1000 |
| es | t | G0_raw_stale | random | 0.217 | 0.018 | 0.496 | 10 | 1000 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | amplified | 0.351 | 0.108 | 0.609 | 10 | 1000 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.730 | 0.453 | 0.997 | 10 | 1000 |
| es | t | G1_stale_mcnemar | random | 0.346 | 0.117 | 0.583 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G2_fresh_replay | amplified | 0.310 | 0.078 | 0.566 | 10 | 1000 |
| es | t | G2_fresh_replay | cross_rendered | 0.416 | 0.156 | 0.682 | 10 | 1000 |
| es | t | G2_fresh_replay | random | 0.327 | 0.109 | 0.569 | 10 | 1000 |
| es | t | G2_fresh_replay | replay | 0.751 | 0.488 | 0.972 | 10 | 1000 |
| es | t | G2_fresh_replay | replay_fixed | 0.272 | 0.089 | 0.488 | 10 | 1000 |
| es | t | G3L_per_language | - | 0.052 | 0.000 | 0.152 | 10 | 1000 |
| es | t | G3_representative | - | 0.198 | 0.000 | 0.491 | 10 | 1000 |
| es | t | G4_stratified | - | 0.085 | 0.000 | 0.248 | 10 | 1000 |
| es | t | G4_stratified_anytime | - | 0.145 | 0.000 | 0.353 | 10 | 1000 |
| es | t | G4_stratified_fixed_alpha | - | 0.083 | 0.000 | 0.245 | 10 | 1000 |
| es | t0 | G0_raw_stale | amplified | 0.219 | 0.006 | 0.445 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.699 | 0.399 | 0.997 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.317 | 0.078 | 0.574 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.435 | 0.173 | 0.697 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.702 | 0.404 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.440 | 0.145 | 0.735 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.435 | 0.173 | 0.697 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.702 | 0.404 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.440 | 0.145 | 0.735 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.031 | 0.000 | 0.077 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.343 | 0.093 | 0.629 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.002 | 0.000 | 0.006 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.216 | 0.027 | 0.449 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G0_raw_stale | amplified | 0.236 | 0.026 | 0.482 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.620 | 0.343 | 0.864 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.235 | 0.039 | 0.481 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.395 | 0.112 | 0.677 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.729 | 0.448 | 0.995 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.370 | 0.122 | 0.628 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.385 | 0.115 | 0.659 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.428 | 0.173 | 0.701 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.370 | 0.122 | 0.640 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.761 | 0.498 | 0.965 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.271 | 0.082 | 0.502 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.063 | 0.000 | 0.178 | 10 | 1000 |
| zh | t | G3_representative | - | 0.294 | 0.093 | 0.588 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.126 | 0.000 | 0.317 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.177 | 0.000 | 0.398 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.105 | 0.000 | 0.280 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.236 | 0.062 | 0.468 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.698 | 0.398 | 0.996 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.243 | 0.075 | 0.459 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.421 | 0.163 | 0.677 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.702 | 0.402 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.396 | 0.102 | 0.691 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.004 | 0.000 | 0.012 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.421 | 0.163 | 0.677 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.702 | 0.402 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.396 | 0.102 | 0.691 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.004 | 0.000 | 0.012 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.078 | 0.000 | 0.186 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.285 | 0.084 | 0.536 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.039 | 0.000 | 0.113 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.284 | 0.027 | 0.561 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.023 | 0.000 | 0.069 | 10 | 1000 |
| sw | t | G0_raw_stale | amplified | 0.318 | 0.095 | 0.590 | 10 | 1000 |
| sw | t | G0_raw_stale | cross_rendered | 0.742 | 0.475 | 0.951 | 10 | 1000 |
| sw | t | G0_raw_stale | random | 0.367 | 0.130 | 0.632 | 10 | 1000 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | amplified | 0.474 | 0.214 | 0.728 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.820 | 0.566 | 0.998 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | random | 0.569 | 0.316 | 0.802 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | amplified | 0.465 | 0.210 | 0.724 | 10 | 1000 |
| sw | t | G2_fresh_replay | cross_rendered | 0.580 | 0.330 | 0.805 | 10 | 1000 |
| sw | t | G2_fresh_replay | random | 0.560 | 0.315 | 0.804 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay | 0.851 | 0.615 | 0.994 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay_fixed | 0.207 | 0.039 | 0.413 | 10 | 1000 |
| sw | t | G3L_per_language | - | 0.002 | 0.000 | 0.005 | 10 | 1000 |
| sw | t | G3_representative | - | 0.396 | 0.101 | 0.695 | 10 | 1000 |
| sw | t | G4_stratified | - | 0.011 | 0.001 | 0.024 | 10 | 1000 |
| sw | t | G4_stratified_anytime | - | 0.104 | 0.034 | 0.176 | 10 | 1000 |
| sw | t | G4_stratified_fixed_alpha | - | 0.006 | 0.001 | 0.013 | 10 | 1000 |
| sw | t0 | G0_raw_stale | amplified | 0.347 | 0.142 | 0.563 | 12 | 1200 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.831 | 0.583 | 0.998 | 12 | 1200 |
| sw | t0 | G0_raw_stale | random | 0.510 | 0.246 | 0.767 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.562 | 0.300 | 0.813 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.835 | 0.588 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | random | 0.619 | 0.341 | 0.866 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | amplified | 0.562 | 0.300 | 0.813 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.835 | 0.588 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | random | 0.619 | 0.341 | 0.866 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G3L_per_language | - | 0.067 | 0.000 | 0.173 | 12 | 1200 |
| sw | t0 | G3_representative | - | 0.542 | 0.263 | 0.798 | 12 | 1200 |
| sw | t0 | G4_stratified | - | 0.002 | 0.000 | 0.005 | 12 | 1200 |
| sw | t0 | G4_stratified_anytime | - | 0.275 | 0.083 | 0.493 | 12 | 1200 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 12 | 1200 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.115 | 0.556 | 0.219 | 0.739 | False | 0.555 | 0.223 |
| t | qwen3-8b | qwen3-8b-q8 | 0.120 | 0.601 | 0.254 | 0.793 | False | 0.603 | 0.256 |
| t | qwen3-8b | qwen3-8b-q4 | 0.064 | 0.509 | 0.198 | 0.587 | False | 0.506 | 0.206 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.085 | 0.637 | 0.161 | 0.761 | False | 0.646 | 0.154 |
| t | qwen3-8b | qwen3-8b-k2 | 0.271 | 0.880 | 0.137 | 0.950 | False | 0.880 | 0.139 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.180 | 0.767 | 0.164 | 0.842 | False | 0.763 | 0.175 |
| t | qwen3-8b | llama31-8b-bf16 | 0.184 | 0.545 | 0.290 | 0.721 | False | 0.546 | 0.285 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.081 | 0.463 | 0.172 | 0.676 | False | 0.468 | 0.179 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.043 | 0.446 | 0.117 | 0.571 | False | 0.431 | 0.117 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.180 | 0.767 | 0.156 | 0.842 | False | 0.769 | 0.155 |
| t | gemma3-12b | gemma3-12b-q8 | 0.180 | 0.721 | 0.155 | 0.830 | False | 0.712 | 0.160 |
| t | gemma3-12b | gemma3-12b-q4 | 0.181 | 0.713 | 0.152 | 0.833 | False | 0.711 | 0.148 |
| t | gemma3-12b | gemma3-12b-qat | 0.155 | 0.704 | 0.145 | 0.793 | False | 0.705 | 0.150 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.306 | 0.840 | 0.221 | 0.940 | False | 0.836 | 0.234 |
| t | gemma3-12b | gemma3-12b-k2 | 0.261 | 0.915 | 0.092 | 0.948 | False | 0.913 | 0.094 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.115 | 0.556 | 0.131 | 0.739 | False | 0.560 | 0.131 |
| t | gemma3-12b | llama31-8b-bf16 | 0.184 | 0.545 | 0.260 | 0.721 | False | 0.543 | 0.264 |
| t | llama31-8b | llama31-8b-bf16 | 0.184 | 0.545 | 0.201 | 0.721 | False | 0.545 | 0.196 |
| t | llama31-8b | llama31-8b-q8 | 0.188 | 0.532 | 0.238 | 0.676 | False | 0.537 | 0.241 |
| t | llama31-8b | llama31-8b-q4 | 0.179 | 0.527 | 0.240 | 0.699 | False | 0.529 | 0.244 |
| t | llama31-8b | llama32-3b-bf16 | 0.329 | 0.692 | 0.521 | 0.804 | False | 0.692 | 0.519 |
| t | llama31-8b | llama31-8b-k2 | 0.227 | 0.750 | 0.178 | 0.862 | False | 0.748 | 0.181 |
| t | llama31-8b | qwen3-8b-bf16 | 0.115 | 0.556 | 0.093 | 0.739 | False | 0.557 | 0.094 |
| t | llama31-8b | gemma3-12b-bf16 | 0.180 | 0.767 | 0.098 | 0.842 | False | 0.770 | 0.099 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.081 | 0.463 | 0.174 | 0.676 | False | 0.468 | 0.176 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.113 | 0.556 | 0.244 | 0.722 | False | 0.555 | 0.249 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.115 | 0.556 | 0.190 | 0.739 | False | 0.558 | 0.193 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.093 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.093 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.056 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.078 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.276 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.165 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.049 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.165 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.146 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.311 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.249 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.093 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.169 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.193 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.290 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.230 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.093 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.165 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.093 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.199 | 0.173 | 0.228 | 800 | 0.037 | 0.032 | 0.043 | 4831 | 0.435 | 438.910 |
| t | G2_fresh_replay | replay_fixed | 0.184 | 0.158 | 0.212 | 800 | 0.035 | 0.030 | 0.040 | 4831 | 0.821 | 403.413 |
| t | G3L_per_language | - | 0.495 | 0.460 | 0.530 | 800 | 0.113 | 0.104 | 0.122 | 4831 | 0.997 | 4000.000 |
| t | G3_representative | - | 0.246 | 0.218 | 0.277 | 800 | 0.048 | 0.042 | 0.054 | 4831 | 0.969 | 4000.000 |
| t | G4_stratified | - | 0.007 | 0.003 | 0.016 | 800 | 0.001 | 0.001 | 0.003 | 4831 | 0.872 | 4199.586 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4831 | 0.745 | 3298.140 |
| t | G4_stratified_fixed_alpha | - | 0.111 | 0.091 | 0.135 | 800 | 0.019 | 0.016 | 0.024 | 4831 | 0.989 | 4165.129 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 0.338 | 338.291 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 0.938 | 245.689 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 0.994 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 0.972 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 0.995 | 4130.767 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 0.930 | 3297.645 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4782 | 1.000 | 4110.786 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.084 | 0.129 | 0.467 | 1.000 | 19 |
| t | replay | 100 | 99.403 | 0.059 | 0.120 | 0.431 | 1.000 | 19 |
| t | replay | 200 | 143.896 | 0.050 | 0.119 | 0.422 | 1.000 | 19 |
| t | replay | 400 | 151.959 | 0.047 | 0.115 | 0.419 | 1.000 | 19 |
| t | replay | 800 | 185.101 | 0.043 | 0.114 | 0.411 | 1.000 | 19 |
| t | replay | 1600 | 231.904 | 0.039 | 0.114 | 0.398 | 1.000 | 19 |
| t | replay_fixed | 50 | 49.410 | 0.076 | 0.135 | 0.207 |  | 19 |
| t | replay_fixed | 100 | 80.680 | 0.063 | 0.133 | 0.139 |  | 19 |
| t | replay_fixed | 200 | 124.268 | 0.056 | 0.128 | 0.130 |  | 19 |
| t | replay_fixed | 400 | 130.949 | 0.052 | 0.132 | 0.127 |  | 19 |
| t | replay_fixed | 800 | 164.537 | 0.046 | 0.136 | 0.148 |  | 19 |
| t | replay_fixed | 1600 | 208.946 | 0.039 | 0.139 | 0.175 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.053 | 0.452 | 0.474 | 1.000 | 19 |
| t0 | replay | 100 | 89.147 | 0.036 | 0.450 | 0.474 | 1.000 | 19 |
| t0 | replay | 200 | 111.425 | 0.029 | 0.450 | 0.474 | 1.000 | 19 |
| t0 | replay | 400 | 118.136 | 0.028 | 0.449 | 0.474 | 1.000 | 19 |
| t0 | replay | 800 | 146.482 | 0.023 | 0.448 | 0.474 | 1.000 | 19 |
| t0 | replay | 1600 | 180.118 | 0.018 | 0.441 | 0.474 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 45.772 | 0.058 | 0.370 | 0.461 |  | 19 |
| t0 | replay_fixed | 100 | 74.029 | 0.050 | 0.370 | 0.477 |  | 19 |
| t0 | replay_fixed | 200 | 102.265 | 0.044 | 0.369 | 0.482 |  | 19 |
| t0 | replay_fixed | 400 | 107.360 | 0.042 | 0.368 | 0.496 |  | 19 |
| t0 | replay_fixed | 800 | 136.501 | 0.036 | 0.365 | 0.520 |  | 19 |
| t0 | replay_fixed | 1600 | 168.535 | 0.032 | 0.366 | 0.526 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.719 | 0.446 | 0.972 | 9 | 600 | 0.346 |
| t | 0.500 | G2_fresh_replay | sw | 0.804 | 0.541 | 1.000 | 9 | 600 | 0.346 |
| t | 0.500 | G2_fresh_replay | zh | 0.728 | 0.456 | 1.000 | 9 | 600 | 0.346 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.036 | 0.000 | 0.108 | 9 | 600 | 0.346 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.346 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.094 | 0.000 | 0.272 | 9 | 600 | 0.346 |
| t | 0.700 | G2_fresh_replay | es | 0.724 | 0.455 | 0.967 | 9 | 600 | 0.420 |
| t | 0.700 | G2_fresh_replay | sw | 0.820 | 0.583 | 1.000 | 9 | 600 | 0.420 |
| t | 0.700 | G2_fresh_replay | zh | 0.735 | 0.459 | 1.000 | 9 | 600 | 0.420 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.048 | 0.000 | 0.141 | 9 | 600 | 0.420 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.002 | 0.000 | 0.006 | 9 | 600 | 0.420 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.113 | 0.000 | 0.302 | 9 | 600 | 0.420 |
| t | 0.900 | G2_fresh_replay | es | 0.711 | 0.435 | 0.946 | 9 | 600 | 0.628 |
| t | 0.900 | G2_fresh_replay | sw | 0.820 | 0.593 | 0.989 | 9 | 600 | 0.628 |
| t | 0.900 | G2_fresh_replay | zh | 0.735 | 0.456 | 0.983 | 9 | 600 | 0.628 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.044 | 0.000 | 0.130 | 9 | 600 | 0.628 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.004 | 0.000 | 0.007 | 9 | 600 | 0.628 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.131 | 0.000 | 0.324 | 9 | 600 | 0.628 |
| t | 0.970 | G2_fresh_replay | es | 0.683 | 0.420 | 0.911 | 9 | 600 | 0.838 |
| t | 0.970 | G2_fresh_replay | sw | 0.790 | 0.580 | 0.958 | 9 | 600 | 0.838 |
| t | 0.970 | G2_fresh_replay | zh | 0.728 | 0.452 | 0.948 | 9 | 600 | 0.838 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.044 | 0.000 | 0.133 | 9 | 600 | 0.838 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.016 | 0.000 | 0.042 | 9 | 600 | 0.838 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.133 | 0.000 | 0.337 | 9 | 600 | 0.838 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.303 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.303 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.303 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.303 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.303 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.303 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.357 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.357 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.357 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.357 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.357 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.357 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.552 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.552 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.552 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.002 | 0.000 | 0.006 | 9 | 600 | 0.552 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.002 | 0.000 | 0.005 | 10 | 720 | 0.552 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.022 | 0.000 | 0.063 | 9 | 600 | 0.552 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.782 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.782 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.782 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.033 | 0.000 | 0.100 | 9 | 600 | 0.782 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.030 | 0.000 | 0.090 | 10 | 720 | 0.782 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.119 | 0.000 | 0.289 | 9 | 600 | 0.782 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.019 | 0.000 | 0.039 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | es | 0.178 | 0.008 | 0.403 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | sw | 0.393 | 0.122 | 0.672 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 1000 |  | zh | 0.272 | 0.008 | 0.544 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | sw | 0.372 | 0.111 | 0.650 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 2000 |  | zh | 0.269 | 0.000 | 0.556 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | sw | 0.358 | 0.111 | 0.636 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 4000 |  | zh | 0.262 | 0.000 | 0.556 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | sw | 0.364 | 0.111 | 0.642 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | zh | 0.265 | 0.000 | 0.556 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.033 | 0.000 | 0.083 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.132 | 0.025 | 0.264 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.175 | 0.072 | 0.278 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.240 | 0.025 | 0.481 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.042 | 0.000 | 0.103 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.094 | 0.008 | 0.214 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.096 | 0.025 | 0.174 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.217 | 0.008 | 0.436 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.058 | 0.000 | 0.128 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.104 | 0.019 | 0.219 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.076 | 0.017 | 0.144 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.222 | 0.000 | 0.444 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.056 | 0.000 | 0.161 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.053 | 0.003 | 0.114 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.176 | 0.003 | 0.389 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.008 | 0.000 | 0.019 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.054 | 0.003 | 0.146 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.014 | 0.000 | 0.028 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.131 | 0.000 | 0.325 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.011 | 0.000 | 0.022 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.053 | 0.003 | 0.144 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.010 | 0.000 | 0.022 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.122 | 0.000 | 0.317 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.043 | 0.000 | 0.129 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.006 | 0.000 | 0.014 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.136 | 0.000 | 0.342 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.032 | 0.000 | 0.096 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.092 | 0.000 | 0.275 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.047 | 0.000 | 0.142 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.028 | 0.000 | 0.083 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.083 | 0.000 | 0.244 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.007 | 0.000 | 0.021 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.047 | 0.000 | 0.142 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.022 | 0.000 | 0.067 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.004 | 0.000 | 0.011 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.353 | 0.114 | 0.628 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.544 | 0.249 | 0.824 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.338 | 0.072 | 0.600 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.319 | 0.100 | 0.589 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.522 | 0.230 | 0.800 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.275 | 0.050 | 0.508 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.292 | 0.061 | 0.553 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.505 | 0.220 | 0.785 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.233 | 0.031 | 0.456 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.264 | 0.056 | 0.542 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.494 | 0.200 | 0.787 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.171 | 0.000 | 0.394 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.039 | 0.000 | 0.117 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.033 | 0.000 | 0.100 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.044 | 0.000 | 0.133 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.005 | 0.000 | 0.015 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.042 | 0.000 | 0.114 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.053 | 0.000 | 0.158 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.003 | 0.000 | 0.008 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.050 | 0.000 | 0.144 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.025 | 0.000 | 0.075 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.033 | 0.000 | 0.100 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.374 | 0.312 | 0.218 | 0.283 |
| es | 0.165 | 0.152 | 0.105 | 0.160 |
| sw | 0.078 | 0.187 | 0.208 | 0.060 |
| zh | 0.381 | 0.340 | 0.173 | 0.377 |

## Language transfer: t_cross_rendered

| source_lang | en | es | sw | zh |
|---|---|---|---|---|
| en | 0.372 | 0.587 | 0.650 | 0.790 |
| es | 0.380 | 0.162 | 0.083 | 0.667 |
| sw | 0.796 | 0.533 | 0.180 | 0.780 |
| zh | 0.378 | 0.312 | 0.058 | 0.382 |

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
| en | 0.000 | 0.500 | 0.417 | 0.200 |
| es | 0.429 | 0.000 | 0.000 | 0.300 |
| sw | 1.000 | 0.400 | 0.000 | 0.400 |
| zh | 0.429 | 0.200 | 0.000 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.528 | 0.900 | 0.844 |
| model_swap | 1.000 | 0.892 |  | 0.811 |
| prompt |  | 0.758 |  | 1.000 |
| quantization | 0.861 | 0.661 |  | 0.906 |
| retriever | 1.000 | 0.761 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.978 | 1.000 | 0.922 |
| model_swap | 1.000 | 1.000 |  | 0.994 |
| prompt |  | 0.933 |  | 1.000 |
| quantization | 0.867 | 0.617 |  | 0.844 |
| retriever | 1.000 | 0.961 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.617 | 0.550 | 0.833 |
| model_swap | 1.000 | 0.483 |  | 0.817 |
| prompt |  | 0.967 |  | 1.000 |
| quantization | 0.806 | 0.650 |  | 0.839 |
| retriever | 1.000 | 0.628 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.833 | 0.683 | 0.994 |
| model_swap | 1.000 | 0.850 |  | 0.994 |
| prompt |  | 0.567 |  | 1.000 |
| quantization | 0.694 | 0.289 |  | 0.550 |
| retriever | 1.000 | 0.917 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.356 | 0.183 | 0.944 |
| model_swap | 1.000 | 0.708 | 0.000 | 0.744 |
| prompt |  | 0.475 |  | 1.000 |
| quantization | 0.942 | 0.356 | 0.017 | 0.539 |
| retriever | 1.000 | 0.706 | 0.000 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.183 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.000 | 1.000 |
| prompt |  | 0.883 |  | 1.000 |
| quantization | 1.000 | 0.939 | 0.150 | 0.522 |
| retriever | 1.000 | 1.000 | 0.750 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.678 | 0.133 | 0.850 |
| model_swap | 1.000 | 0.500 | 0.000 | 0.878 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.672 | 0.083 | 0.894 |
| retriever | 1.000 | 0.667 | 0.067 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.839 | 1.000 | 0.861 |
| retriever | 1.000 | 1.000 | 1.000 |  |
