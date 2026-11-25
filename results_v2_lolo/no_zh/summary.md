# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.003 | -0.008 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.041 | -0.053 | 0.022 | -0.032 | 0.177 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.015 | -0.020 | -0.034 | 0.048 | 0.135 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.167 | 0.187 | 0.096 | -0.004 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.068 | 0.069 | 0.103 | 0.099 | -0.186 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.080 | 0.083 | 0.053 | 0.116 | 0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.027 | -0.027 | -0.016 | -0.003 | -0.118 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.060 | -0.066 | -0.023 | -0.035 | 0.000 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.004 | 0.001 | -0.002 | 0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.003 | 0.006 | -0.011 | -0.026 | -0.020 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.020 | -0.026 | 0.007 | 0.035 | 0.016 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.131 | 0.140 | 0.075 | 0.011 | 0.196 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.076 | 0.087 | 0.021 | -0.016 | 0.024 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.068 | -0.069 | -0.103 | -0.099 | 0.186 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.013 | 0.014 | -0.050 | 0.017 | 0.198 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.005 | 0.006 | 0.001 | -0.007 | -0.007 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.002 | 0.002 | 0.016 | -0.009 | -0.037 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.124 | 0.109 | 0.235 | 0.215 | 0.103 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.042 | 0.046 | 0.022 | 0.006 | 0.043 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.080 | -0.083 | -0.053 | -0.116 | -0.012 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.013 | -0.014 | 0.050 | -0.017 | -0.198 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.043 | 0.044 | 0.033 | 0.043 | 0.039 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.027 | 0.027 | 0.016 | 0.003 | 0.118 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.001 | 0.000 | 0.003 | -0.025 | -0.005 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.038 | -0.052 | 0.028 | -0.035 | 0.255 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.012 | -0.020 | -0.030 | 0.075 | 0.195 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.181 | 0.200 | 0.122 | 0.013 | 0.015 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.073 | 0.072 | 0.105 | 0.113 | -0.120 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.082 | 0.090 | 0.007 | 0.082 | 0.045 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.004 | 0.007 | -0.013 | 0.020 | -0.083 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.045 | -0.050 | -0.025 | -0.003 | 0.010 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.004 | 0.005 | 0.005 | -0.007 | -0.005 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.007 | 0.010 | -0.007 | -0.013 | -0.033 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.018 | -0.025 | 0.013 | 0.030 | 0.030 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.143 | 0.155 | 0.072 | 0.028 | 0.182 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.083 | 0.095 | 0.025 | -0.003 | 0.022 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.073 | -0.072 | -0.105 | -0.113 | 0.120 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.009 | 0.018 | -0.098 | -0.030 | 0.165 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.010 | -0.013 | 0.010 | -0.003 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.013 | 0.013 | 0.033 | 0.020 | -0.072 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.113 | 0.098 | 0.233 | 0.195 | 0.070 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.053 | 0.055 | 0.048 | 0.048 | 0.022 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.082 | -0.090 | -0.007 | -0.082 | -0.045 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.009 | -0.018 | 0.098 | 0.030 | -0.165 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.002 | -0.005 | 0.028 | 0.055 | 0.055 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.004 | -0.007 | 0.013 | -0.020 | 0.083 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.351 | 0.330 | 0.372 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.004 | 0.002 | 0.008 | 2000 |
| t | G0_raw_stale | random | 0.283 | 0.264 | 0.304 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.042 | 0.034 | 0.051 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.032 | 0.025 | 0.041 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.993 | 0.988 | 0.996 | 2000 |
| t | G2_fresh_replay | amplified | 0.043 | 0.035 | 0.053 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.039 | 0.031 | 0.048 | 2000 |
| t | G2_fresh_replay | random | 0.028 | 0.021 | 0.036 | 2000 |
| t | G2_fresh_replay | replay | 0.035 | 0.027 | 0.043 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.034 | 0.027 | 0.043 | 2000 |
| t | G3L_per_language | - | 0.113 | 0.099 | 0.127 | 2000 |
| t | G3_representative | - | 0.035 | 0.027 | 0.043 | 2000 |
| t | G4_stratified | - | 0.009 | 0.006 | 0.014 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.006 | 2000 |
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
| t | G0_raw_stale | amplified | 0.919 | 0.784 | 0.996 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.289 | 0.053 | 0.546 | 10 | 1000 |
| t | G0_raw_stale | random | 0.926 | 0.838 | 0.987 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.725 | 0.520 | 0.910 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.176 | 0.000 | 0.412 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.707 | 0.507 | 0.901 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.757 | 0.541 | 0.921 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.625 | 0.372 | 0.840 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.696 | 0.478 | 0.901 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.274 | 0.046 | 0.518 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.885 | 0.789 | 0.964 | 10 | 1000 |
| t | G3L_per_language | - | 0.998 | 0.994 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.903 | 0.711 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.995 | 0.987 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.946 | 0.893 | 0.987 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.996 | 0.990 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.930 | 0.790 | 1.000 | 8 | 800 |
| t0 | G0_raw_stale | cross_rendered | 0.399 | 0.140 | 0.754 | 8 | 800 |
| t0 | G0_raw_stale | random | 0.948 | 0.843 | 1.000 | 8 | 800 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 8 | 800 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G1_stale_mcnemar | amplified | 0.829 | 0.590 | 0.980 | 8 | 800 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.365 | 0.117 | 0.728 | 8 | 800 |
| t0 | G1_stale_mcnemar | random | 0.844 | 0.610 | 0.994 | 8 | 800 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 8 | 800 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G2_fresh_replay | amplified | 0.829 | 0.590 | 0.980 | 8 | 800 |
| t0 | G2_fresh_replay | cross_rendered | 0.365 | 0.117 | 0.728 | 8 | 800 |
| t0 | G2_fresh_replay | random | 0.844 | 0.610 | 0.994 | 8 | 800 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 8 | 800 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G3L_per_language | - | 0.955 | 0.865 | 1.000 | 8 | 800 |
| t0 | G3_representative | - | 0.920 | 0.760 | 1.000 | 8 | 800 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 8 | 800 |
| t0 | G4_stratified_anytime | - | 0.877 | 0.645 | 1.000 | 8 | 800 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 8 | 800 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.072 | 0.017 | 0.159 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.395 | 0.188 | 0.617 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.059 | 0.017 | 0.115 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.153 | 0.041 | 0.297 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.458 | 0.240 | 0.684 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.164 | 0.049 | 0.306 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.136 | 0.032 | 0.271 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.209 | 0.064 | 0.376 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.172 | 0.050 | 0.319 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.403 | 0.201 | 0.625 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.148 | 0.060 | 0.269 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.244 | 0.076 | 0.427 | 18 | 1800 |
| population | t | G3_representative | - | 0.057 | 0.000 | 0.167 | 18 | 1800 |
| population | t | G4_stratified | - | 0.186 | 0.029 | 0.354 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.177 | 0.055 | 0.331 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.193 | 0.041 | 0.361 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.134 | 0.038 | 0.240 | 18 | 1800 |
| population | t0 | G0_raw_stale | cross_rendered | 0.267 | 0.102 | 0.479 | 18 | 1800 |
| population | t0 | G0_raw_stale | random | 0.056 | 0.013 | 0.109 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t0 | G0_raw_stale | replay_fixed | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | amplified | 0.087 | 0.016 | 0.202 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.282 | 0.111 | 0.502 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | random | 0.070 | 0.002 | 0.175 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.524 | 0.302 | 0.745 | 18 | 1800 |
| population | t0 | G2_fresh_replay | amplified | 0.087 | 0.016 | 0.202 | 18 | 1800 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.282 | 0.111 | 0.502 | 18 | 1800 |
| population | t0 | G2_fresh_replay | random | 0.070 | 0.002 | 0.175 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.524 | 0.302 | 0.745 | 18 | 1800 |
| population | t0 | G3L_per_language | - | 0.346 | 0.157 | 0.544 | 18 | 1800 |
| population | t0 | G3_representative | - | 0.038 | 0.000 | 0.109 | 18 | 1800 |
| population | t0 | G4_stratified | - | 0.490 | 0.268 | 0.712 | 18 | 1800 |
| population | t0 | G4_stratified_anytime | - | 0.248 | 0.088 | 0.414 | 18 | 1800 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.495 | 0.273 | 0.717 | 18 | 1800 |
| any_language | t | G0_raw_stale | amplified | 0.296 | 0.104 | 0.493 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.673 | 0.462 | 0.870 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.301 | 0.113 | 0.497 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.167 | 0.000 | 0.333 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | amplified | 0.430 | 0.229 | 0.635 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.736 | 0.522 | 0.931 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.439 | 0.239 | 0.636 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.167 | 0.000 | 0.333 | 18 | 1800 |
| any_language | t | G2_fresh_replay | amplified | 0.412 | 0.208 | 0.621 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.485 | 0.274 | 0.699 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.443 | 0.239 | 0.643 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.681 | 0.472 | 0.871 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.263 | 0.112 | 0.431 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.060 | 0.008 | 0.125 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.329 | 0.109 | 0.548 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.101 | 0.005 | 0.242 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.162 | 0.044 | 0.308 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.092 | 0.004 | 0.222 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | amplified | 0.345 | 0.156 | 0.549 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.751 | 0.566 | 0.928 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | random | 0.430 | 0.223 | 0.633 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.501 | 0.286 | 0.716 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.769 | 0.589 | 0.942 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | random | 0.542 | 0.310 | 0.765 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | amplified | 0.501 | 0.286 | 0.716 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.769 | 0.589 | 0.942 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | random | 0.542 | 0.310 | 0.765 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | replay | 0.941 | 0.824 | 1.000 | 17 | 1700 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t0 | G3L_per_language | - | 0.054 | 0.007 | 0.109 | 17 | 1700 |
| any_language | t0 | G3_representative | - | 0.495 | 0.269 | 0.719 | 17 | 1700 |
| any_language | t0 | G4_stratified | - | 0.059 | 0.000 | 0.176 | 17 | 1700 |
| any_language | t0 | G4_stratified_anytime | - | 0.262 | 0.104 | 0.438 | 17 | 1700 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.059 | 0.000 | 0.176 | 17 | 1700 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.016 | 0.000 | 0.032 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.680 | 0.394 | 0.923 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.036 | 0.000 | 0.072 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.198 | 0.050 | 0.357 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.804 | 0.560 | 0.991 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.229 | 0.059 | 0.409 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.160 | 0.043 | 0.292 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.306 | 0.108 | 0.531 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.229 | 0.059 | 0.412 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.696 | 0.436 | 0.911 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.121 | 0.027 | 0.216 | 9 | 900 |
| en | t | G3L_per_language | - | 0.002 | 0.000 | 0.007 | 9 | 900 |
| en | t | G3_representative | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| en | t | G4_stratified | - | 0.006 | 0.000 | 0.014 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.059 | 0.000 | 0.118 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.004 | 0.000 | 0.011 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.544 | 0.260 | 0.840 | 7 | 700 |
| en | t0 | G0_raw_stale | random | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | amplified | 0.053 | 0.011 | 0.110 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.583 | 0.291 | 0.866 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | random | 0.047 | 0.003 | 0.119 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | amplified | 0.053 | 0.011 | 0.110 | 7 | 700 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.583 | 0.291 | 0.866 | 7 | 700 |
| en | t0 | G2_fresh_replay | random | 0.047 | 0.003 | 0.119 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified_anytime | - | 0.007 | 0.000 | 0.021 | 7 | 700 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G0_raw_stale | amplified | 0.193 | 0.004 | 0.466 | 10 | 1000 |
| es | t | G0_raw_stale | cross_rendered | 0.712 | 0.452 | 0.940 | 10 | 1000 |
| es | t | G0_raw_stale | random | 0.205 | 0.026 | 0.437 | 10 | 1000 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | amplified | 0.323 | 0.104 | 0.565 | 10 | 1000 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.824 | 0.588 | 1.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | random | 0.353 | 0.121 | 0.590 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G2_fresh_replay | amplified | 0.288 | 0.080 | 0.532 | 10 | 1000 |
| es | t | G2_fresh_replay | cross_rendered | 0.409 | 0.171 | 0.682 | 10 | 1000 |
| es | t | G2_fresh_replay | random | 0.344 | 0.121 | 0.578 | 10 | 1000 |
| es | t | G2_fresh_replay | replay | 0.726 | 0.482 | 0.956 | 10 | 1000 |
| es | t | G2_fresh_replay | replay_fixed | 0.286 | 0.104 | 0.501 | 10 | 1000 |
| es | t | G3L_per_language | - | 0.044 | 0.000 | 0.128 | 10 | 1000 |
| es | t | G3_representative | - | 0.196 | 0.001 | 0.485 | 10 | 1000 |
| es | t | G4_stratified | - | 0.092 | 0.000 | 0.267 | 10 | 1000 |
| es | t | G4_stratified_anytime | - | 0.124 | 0.000 | 0.311 | 10 | 1000 |
| es | t | G4_stratified_fixed_alpha | - | 0.082 | 0.000 | 0.238 | 10 | 1000 |
| es | t0 | G0_raw_stale | amplified | 0.217 | 0.000 | 0.440 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.677 | 0.382 | 0.951 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.284 | 0.067 | 0.525 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.368 | 0.120 | 0.642 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.708 | 0.412 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.424 | 0.138 | 0.710 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.368 | 0.120 | 0.642 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.708 | 0.412 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.424 | 0.138 | 0.710 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.040 | 0.000 | 0.112 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.361 | 0.097 | 0.655 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.212 | 0.015 | 0.445 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.282 | 0.007 | 0.575 | 6 | 600 |
| hi | t | G0_raw_stale | cross_rendered | 0.802 | 0.478 | 0.993 | 6 | 600 |
| hi | t | G0_raw_stale | random | 0.337 | 0.022 | 0.675 | 6 | 600 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | amplified | 0.430 | 0.115 | 0.817 | 6 | 600 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.873 | 0.620 | 1.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | random | 0.465 | 0.143 | 0.833 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G2_fresh_replay | amplified | 0.372 | 0.045 | 0.733 | 6 | 600 |
| hi | t | G2_fresh_replay | cross_rendered | 0.452 | 0.158 | 0.827 | 6 | 600 |
| hi | t | G2_fresh_replay | random | 0.475 | 0.155 | 0.828 | 6 | 600 |
| hi | t | G2_fresh_replay | replay | 0.762 | 0.430 | 0.998 | 6 | 600 |
| hi | t | G2_fresh_replay | replay_fixed | 0.312 | 0.088 | 0.603 | 6 | 600 |
| hi | t | G3L_per_language | - | 0.073 | 0.000 | 0.213 | 6 | 600 |
| hi | t | G3_representative | - | 0.335 | 0.002 | 0.670 | 6 | 600 |
| hi | t | G4_stratified | - | 0.142 | 0.002 | 0.417 | 6 | 600 |
| hi | t | G4_stratified_anytime | - | 0.232 | 0.022 | 0.533 | 6 | 600 |
| hi | t | G4_stratified_fixed_alpha | - | 0.135 | 0.000 | 0.398 | 6 | 600 |
| hi | t0 | G0_raw_stale | amplified | 0.228 | 0.000 | 0.518 | 9 | 900 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.762 | 0.444 | 0.986 | 9 | 900 |
| hi | t0 | G0_raw_stale | random | 0.371 | 0.106 | 0.650 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.373 | 0.117 | 0.670 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.780 | 0.456 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | random | 0.477 | 0.169 | 0.781 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | amplified | 0.373 | 0.117 | 0.670 | 9 | 900 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.780 | 0.456 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | random | 0.477 | 0.169 | 0.781 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G3L_per_language | - | 0.038 | 0.000 | 0.104 | 9 | 900 |
| hi | t0 | G3_representative | - | 0.441 | 0.111 | 0.774 | 9 | 900 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G4_stratified_anytime | - | 0.247 | 0.028 | 0.504 | 9 | 900 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t | G0_raw_stale | amplified | 0.357 | 0.106 | 0.619 | 10 | 1000 |
| sw | t | G0_raw_stale | cross_rendered | 0.776 | 0.487 | 0.981 | 10 | 1000 |
| sw | t | G0_raw_stale | random | 0.372 | 0.135 | 0.634 | 10 | 1000 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | amplified | 0.520 | 0.264 | 0.763 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.832 | 0.588 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | random | 0.570 | 0.318 | 0.800 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | amplified | 0.520 | 0.271 | 0.763 | 10 | 1000 |
| sw | t | G2_fresh_replay | cross_rendered | 0.601 | 0.336 | 0.855 | 10 | 1000 |
| sw | t | G2_fresh_replay | random | 0.581 | 0.329 | 0.820 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay | 0.820 | 0.600 | 1.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay_fixed | 0.235 | 0.055 | 0.438 | 10 | 1000 |
| sw | t | G3L_per_language | - | 0.002 | 0.000 | 0.006 | 10 | 1000 |
| sw | t | G3_representative | - | 0.397 | 0.101 | 0.696 | 10 | 1000 |
| sw | t | G4_stratified | - | 0.009 | 0.001 | 0.018 | 10 | 1000 |
| sw | t | G4_stratified_anytime | - | 0.104 | 0.038 | 0.170 | 10 | 1000 |
| sw | t | G4_stratified_fixed_alpha | - | 0.006 | 0.000 | 0.012 | 10 | 1000 |
| sw | t0 | G0_raw_stale | amplified | 0.367 | 0.141 | 0.598 | 12 | 1200 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.817 | 0.576 | 0.988 | 12 | 1200 |
| sw | t0 | G0_raw_stale | random | 0.512 | 0.252 | 0.759 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.535 | 0.286 | 0.776 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.835 | 0.588 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | random | 0.603 | 0.337 | 0.850 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | amplified | 0.535 | 0.286 | 0.776 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.835 | 0.588 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | random | 0.603 | 0.337 | 0.850 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G3L_per_language | - | 0.044 | 0.002 | 0.101 | 12 | 1200 |
| sw | t0 | G3_representative | - | 0.564 | 0.302 | 0.825 | 12 | 1200 |
| sw | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G4_stratified_anytime | - | 0.268 | 0.078 | 0.483 | 12 | 1200 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 12 | 1200 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.122 | 0.564 | 0.264 | 0.739 | False | 0.572 | 0.273 |
| t | qwen3-8b | qwen3-8b-q8 | 0.126 | 0.593 | 0.274 | 0.793 | False | 0.588 | 0.270 |
| t | qwen3-8b | qwen3-8b-q4 | 0.070 | 0.531 | 0.225 | 0.597 | False | 0.513 | 0.227 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.093 | 0.660 | 0.186 | 0.767 | False | 0.661 | 0.191 |
| t | qwen3-8b | qwen3-8b-k2 | 0.275 | 0.869 | 0.139 | 0.949 | False | 0.868 | 0.148 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.189 | 0.805 | 0.183 | 0.848 | False | 0.810 | 0.190 |
| t | qwen3-8b | llama31-8b-bf16 | 0.188 | 0.530 | 0.337 | 0.715 | False | 0.525 | 0.336 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.086 | 0.493 | 0.188 | 0.680 | False | 0.498 | 0.190 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.047 | 0.442 | 0.148 | 0.579 | False | 0.452 | 0.145 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.189 | 0.805 | 0.175 | 0.848 | False | 0.802 | 0.175 |
| t | gemma3-12b | gemma3-12b-q8 | 0.188 | 0.746 | 0.163 | 0.835 | False | 0.749 | 0.167 |
| t | gemma3-12b | gemma3-12b-q4 | 0.189 | 0.756 | 0.173 | 0.840 | False | 0.756 | 0.174 |
| t | gemma3-12b | gemma3-12b-qat | 0.164 | 0.744 | 0.156 | 0.799 | False | 0.740 | 0.161 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.310 | 0.837 | 0.226 | 0.940 | False | 0.840 | 0.238 |
| t | gemma3-12b | gemma3-12b-k2 | 0.267 | 0.900 | 0.112 | 0.947 | False | 0.902 | 0.109 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.122 | 0.564 | 0.165 | 0.739 | False | 0.562 | 0.164 |
| t | gemma3-12b | llama31-8b-bf16 | 0.188 | 0.530 | 0.299 | 0.715 | False | 0.522 | 0.296 |
| t | llama31-8b | llama31-8b-bf16 | 0.188 | 0.530 | 0.239 | 0.715 | False | 0.530 | 0.237 |
| t | llama31-8b | llama31-8b-q8 | 0.191 | 0.522 | 0.270 | 0.673 | False | 0.523 | 0.270 |
| t | llama31-8b | llama31-8b-q4 | 0.177 | 0.507 | 0.260 | 0.694 | False | 0.505 | 0.258 |
| t | llama31-8b | llama32-3b-bf16 | 0.331 | 0.691 | 0.546 | 0.804 | False | 0.694 | 0.547 |
| t | llama31-8b | llama31-8b-k2 | 0.231 | 0.748 | 0.196 | 0.862 | False | 0.747 | 0.196 |
| t | llama31-8b | qwen3-8b-bf16 | 0.122 | 0.564 | 0.120 | 0.739 | False | 0.566 | 0.116 |
| t | llama31-8b | gemma3-12b-bf16 | 0.189 | 0.805 | 0.112 | 0.848 | False | 0.807 | 0.110 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.086 | 0.493 | 0.191 | 0.680 | False | 0.492 | 0.191 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.119 | 0.598 | 0.266 | 0.728 | False | 0.595 | 0.269 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.122 | 0.564 | 0.233 | 0.739 | False | 0.566 | 0.231 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.060 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.086 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.280 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.103 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.054 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.176 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.178 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.153 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.315 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.255 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.171 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.193 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.293 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.234 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.103 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.105 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.214 | 0.187 | 0.244 | 799 | 0.040 | 0.035 | 0.046 | 4883 | 0.523 | 507.976 |
| t | G2_fresh_replay | replay_fixed | 0.180 | 0.155 | 0.208 | 799 | 0.034 | 0.029 | 0.039 | 4883 | 0.912 | 407.570 |
| t | G3L_per_language | - | 0.527 | 0.492 | 0.561 | 799 | 0.122 | 0.113 | 0.131 | 4883 | 0.999 | 4000.000 |
| t | G3_representative | - | 0.243 | 0.214 | 0.274 | 799 | 0.043 | 0.038 | 0.049 | 4883 | 0.966 | 4000.000 |
| t | G4_stratified | - | 0.005 | 0.002 | 0.013 | 799 | 0.001 | 0.000 | 0.002 | 4883 | 0.912 | 4219.629 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.009 | 799 | 0.000 | 0.000 | 0.001 | 4883 | 0.754 | 3408.111 |
| t | G4_stratified_fixed_alpha | - | 0.144 | 0.121 | 0.170 | 799 | 0.025 | 0.021 | 0.030 | 4883 | 0.998 | 4185.024 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 0.252 | 389.150 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 0.917 | 239.459 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 0.986 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 0.978 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 0.996 | 4131.716 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 0.933 | 3340.225 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4870 | 1.000 | 4111.319 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.090 | 0.126 | 0.475 | 0.996 | 19 |
| t | replay | 100 | 99.980 | 0.061 | 0.115 | 0.427 | 0.997 | 19 |
| t | replay | 200 | 157.176 | 0.050 | 0.112 | 0.404 | 1.000 | 19 |
| t | replay | 400 | 167.095 | 0.047 | 0.109 | 0.407 | 1.000 | 19 |
| t | replay | 800 | 209.137 | 0.044 | 0.109 | 0.412 | 1.000 | 19 |
| t | replay | 1600 | 270.821 | 0.039 | 0.109 | 0.416 | 1.000 | 19 |
| t | replay_fixed | 50 | 49.993 | 0.080 | 0.130 | 0.219 | 1.000 | 19 |
| t | replay_fixed | 100 | 85.538 | 0.062 | 0.124 | 0.168 |  | 19 |
| t | replay_fixed | 200 | 122.787 | 0.055 | 0.120 | 0.153 |  | 19 |
| t | replay_fixed | 400 | 128.612 | 0.055 | 0.121 | 0.142 |  | 19 |
| t | replay_fixed | 800 | 162.312 | 0.046 | 0.120 | 0.131 |  | 19 |
| t | replay_fixed | 1600 | 209.108 | 0.041 | 0.122 | 0.181 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.057 | 0.426 | 0.444 | 1.000 | 19 |
| t0 | replay | 100 | 94.971 | 0.035 | 0.429 | 0.444 | 1.000 | 19 |
| t0 | replay | 200 | 120.444 | 0.029 | 0.425 | 0.444 | 1.000 | 19 |
| t0 | replay | 400 | 128.686 | 0.027 | 0.425 | 0.444 | 1.000 | 19 |
| t0 | replay | 800 | 163.817 | 0.023 | 0.420 | 0.444 | 1.000 | 19 |
| t0 | replay | 1600 | 207.075 | 0.017 | 0.415 | 0.444 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 49.325 | 0.057 | 0.381 | 0.515 |  | 19 |
| t0 | replay_fixed | 100 | 78.676 | 0.047 | 0.382 | 0.521 |  | 19 |
| t0 | replay_fixed | 200 | 102.436 | 0.042 | 0.379 | 0.522 |  | 19 |
| t0 | replay_fixed | 400 | 108.809 | 0.040 | 0.379 | 0.532 |  | 19 |
| t0 | replay_fixed | 800 | 139.462 | 0.034 | 0.377 | 0.551 |  | 19 |
| t0 | replay_fixed | 1600 | 174.727 | 0.029 | 0.380 | 0.556 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.730 | 0.480 | 0.948 | 9 | 600 | 0.284 |
| t | 0.500 | G2_fresh_replay | hi | 0.708 | 0.375 | 1.000 | 6 | 360 | 0.284 |
| t | 0.500 | G2_fresh_replay | sw | 0.754 | 0.483 | 1.000 | 9 | 600 | 0.284 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.039 | 0.000 | 0.113 | 9 | 600 | 0.284 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.108 | 0.000 | 0.325 | 6 | 360 | 0.284 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.002 | 0.000 | 0.006 | 9 | 600 | 0.284 |
| t | 0.700 | G2_fresh_replay | es | 0.733 | 0.491 | 0.954 | 9 | 600 | 0.352 |
| t | 0.700 | G2_fresh_replay | hi | 0.736 | 0.403 | 1.000 | 6 | 360 | 0.352 |
| t | 0.700 | G2_fresh_replay | sw | 0.778 | 0.537 | 1.000 | 9 | 600 | 0.352 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.041 | 0.000 | 0.122 | 9 | 600 | 0.352 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.111 | 0.000 | 0.333 | 6 | 360 | 0.352 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.352 |
| t | 0.900 | G2_fresh_replay | es | 0.698 | 0.430 | 0.948 | 9 | 600 | 0.561 |
| t | 0.900 | G2_fresh_replay | hi | 0.772 | 0.439 | 1.000 | 6 | 360 | 0.561 |
| t | 0.900 | G2_fresh_replay | sw | 0.796 | 0.563 | 1.000 | 9 | 600 | 0.561 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.040 | 0.002 | 0.112 | 9 | 600 | 0.561 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.125 | 0.000 | 0.369 | 6 | 360 | 0.561 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.006 | 0.000 | 0.011 | 9 | 600 | 0.561 |
| t | 0.970 | G2_fresh_replay | es | 0.689 | 0.411 | 0.933 | 9 | 600 | 0.794 |
| t | 0.970 | G2_fresh_replay | hi | 0.789 | 0.456 | 1.000 | 6 | 360 | 0.794 |
| t | 0.970 | G2_fresh_replay | sw | 0.797 | 0.570 | 0.981 | 9 | 600 | 0.794 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.045 | 0.000 | 0.136 | 9 | 600 | 0.794 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.131 | 0.000 | 0.386 | 6 | 360 | 0.794 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.005 | 0.000 | 0.011 | 9 | 600 | 0.794 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.259 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.259 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.259 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.259 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.259 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.259 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.310 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.310 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.310 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.310 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.310 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.310 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.499 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.499 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.499 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.499 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.499 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.499 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.745 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.745 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.745 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.015 | 0.000 | 0.044 | 9 | 600 | 0.745 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.017 | 0.000 | 0.050 | 8 | 540 | 0.745 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.013 | 0.000 | 0.040 | 10 | 720 | 0.745 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.014 | 0.000 | 0.033 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G3_representative | 1000 |  | es | 0.174 | 0.008 | 0.404 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G3_representative | 1000 |  | hi | 0.346 | 0.012 | 0.679 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G3_representative | 1000 |  | sw | 0.389 | 0.117 | 0.672 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G3_representative | 2000 |  | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | es | 0.162 | 0.003 | 0.385 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | sw | 0.386 | 0.111 | 0.667 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | es | 0.165 | 0.000 | 0.387 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | sw | 0.389 | 0.111 | 0.667 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | es | 0.160 | 0.000 | 0.382 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.025 | 0.010 | 0.063 | 160 |
| t | G3_representative | 8000 |  | sw | 0.389 | 0.111 | 0.667 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.031 | 0.000 | 0.069 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.133 | 0.028 | 0.272 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.208 | 0.017 | 0.533 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.171 | 0.067 | 0.276 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.039 | 0.003 | 0.083 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.093 | 0.014 | 0.207 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.163 | 0.004 | 0.442 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.065 | 0.019 | 0.117 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.044 | 0.000 | 0.106 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.097 | 0.014 | 0.211 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.179 | 0.012 | 0.463 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.069 | 0.014 | 0.136 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.061 | 0.003 | 0.167 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.167 | 0.004 | 0.483 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.049 | 0.011 | 0.099 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.006 | 0.000 | 0.014 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.051 | 0.003 | 0.143 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.142 | 0.004 | 0.408 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.008 | 0.003 | 0.017 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.011 | 0.000 | 0.028 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.060 | 0.006 | 0.157 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.150 | 0.000 | 0.433 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.013 | 0.000 | 0.028 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.046 | 0.000 | 0.137 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.158 | 0.000 | 0.450 | 6 | 240 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.014 | 0.000 | 0.033 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.038 | 0.000 | 0.113 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.079 | 0.000 | 0.237 | 6 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.021 | 0.000 | 0.062 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.050 | 0.000 | 0.150 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.019 | 0.000 | 0.058 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.096 | 0.000 | 0.287 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.014 | 0.000 | 0.042 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.017 | 0.000 | 0.050 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.004 | 0.000 | 0.012 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.004 | 0.000 | 0.011 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.364 | 0.114 | 0.642 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.438 | 0.128 | 0.747 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.544 | 0.251 | 0.824 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.322 | 0.094 | 0.597 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.434 | 0.125 | 0.747 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.536 | 0.239 | 0.809 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.317 | 0.094 | 0.586 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.428 | 0.125 | 0.741 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.524 | 0.231 | 0.800 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.267 | 0.056 | 0.536 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.416 | 0.125 | 0.728 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.501 | 0.219 | 0.783 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw |
|---|---|---|---|---|
| en | 0.341 | 0.312 | 0.194 | 0.228 |
| es | 0.194 | 0.162 | 0.183 | 0.110 |
| hi | 0.289 | 0.270 | 0.472 | 0.160 |
| sw | 0.094 | 0.175 | 0.083 | 0.193 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw |
|---|---|---|---|---|
| en | 0.365 | 0.582 | 0.706 | 0.677 |
| es | 0.400 | 0.158 | 0.236 | 0.072 |
| hi | 0.750 | 0.585 | 0.453 | 0.512 |
| sw | 0.820 | 0.515 | 0.792 | 0.193 |

## Language transfer: t0_native

| source_lang | en | es | hi | sw |
|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.000 | 0.000 | 0.000 |
| hi | 0.000 | 0.000 | 0.000 | 0.000 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 |

## Language transfer: t0_cross_rendered

| source_lang | en | es | hi | sw |
|---|---|---|---|---|
| en | 0.000 | 0.500 | 0.331 | 0.417 |
| es | 0.429 | 0.000 | 0.333 | 0.000 |
| hi | 0.857 | 0.500 | 0.000 | 0.250 |
| sw | 1.000 | 0.400 | 0.556 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.611 | 0.917 | 0.828 |
| model_swap | 1.000 | 0.708 |  | 0.761 |
| prompt |  | 0.833 |  | 1.000 |
| quantization | 0.894 | 0.644 |  | 0.856 |
| retriever | 1.000 | 0.689 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.928 | 1.000 | 0.911 |
| model_swap | 1.000 | 0.742 |  | 0.878 |
| prompt |  | 0.908 |  | 1.000 |
| quantization | 0.956 | 0.594 |  | 0.550 |
| retriever | 1.000 | 0.728 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.600 | 0.567 | 0.811 |
| model_swap | 1.000 | 0.483 |  | 0.828 |
| prompt |  | 0.925 |  | 1.000 |
| quantization | 0.811 | 0.556 |  | 0.817 |
| retriever | 1.000 | 0.567 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.800 | 0.717 | 0.972 |
| model_swap | 1.000 | 0.708 |  | 0.950 |
| prompt |  | 0.642 |  | 1.000 |
| quantization | 0.778 | 0.283 |  | 0.422 |
| retriever | 1.000 | 0.861 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.625 | 0.100 | 0.967 |
| model_swap | 1.000 | 1.000 | 0.017 | 0.739 |
| prompt |  | 0.842 |  | 1.000 |
| quantization | 0.900 | 0.542 | 0.000 | 0.528 |
| retriever | 1.000 | 1.000 | 0.033 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.150 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.000 | 0.956 |
| prompt |  | 0.975 |  | 1.000 |
| quantization | 1.000 | 0.967 | 0.150 | 0.617 |
| retriever | 1.000 | 1.000 | 0.083 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.992 | 0.000 | 0.900 |
| model_swap | 1.000 | 1.000 | 0.050 | 0.878 |
| prompt |  | 0.975 |  | 1.000 |
| quantization | 1.000 | 0.958 | 0.050 | 0.906 |
| retriever | 1.000 | 0.992 | 0.033 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.950 | 1.000 | 0.828 |
| retriever | 1.000 | 1.000 | 1.000 |  |
