# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.003 | 0.001 | -0.008 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.039 | -0.053 | 0.022 | -0.003 | -0.032 | 0.177 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.014 | -0.020 | -0.034 | 0.006 | 0.048 | 0.135 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.162 | 0.187 | 0.096 | 0.091 | -0.004 | -0.012 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.067 | 0.069 | 0.103 | 0.062 | 0.099 | -0.186 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.085 | 0.083 | 0.053 | 0.153 | 0.116 | 0.012 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.024 | -0.027 | -0.016 | 0.027 | -0.003 | -0.118 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.056 | -0.066 | -0.023 | 0.001 | -0.035 | 0.000 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.004 | 0.001 | 0.007 | -0.002 | 0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.002 | 0.006 | -0.011 | -0.018 | -0.026 | -0.020 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.017 | -0.026 | 0.007 | 0.020 | 0.035 | 0.016 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.131 | 0.140 | 0.075 | 0.134 | 0.011 | 0.196 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.075 | 0.087 | 0.021 | 0.063 | -0.016 | 0.024 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.067 | -0.069 | -0.103 | -0.062 | -0.099 | 0.186 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.017 | 0.014 | -0.050 | 0.091 | 0.017 | 0.198 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.006 | 0.006 | 0.001 | 0.014 | -0.007 | -0.007 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.006 | 0.002 | 0.016 | 0.063 | -0.009 | -0.037 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.131 | 0.109 | 0.235 | 0.251 | 0.215 | 0.103 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.040 | 0.046 | 0.022 | 0.014 | 0.006 | 0.043 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.085 | -0.083 | -0.053 | -0.153 | -0.116 | -0.012 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.017 | -0.014 | 0.050 | -0.091 | -0.017 | -0.198 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.042 | 0.044 | 0.033 | 0.036 | 0.043 | 0.039 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.024 | 0.027 | 0.016 | -0.027 | 0.003 | 0.118 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.001 | 0.000 | 0.003 | -0.003 | -0.025 | -0.005 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.037 | -0.052 | 0.028 | -0.007 | -0.035 | 0.255 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.011 | -0.020 | -0.030 | 0.010 | 0.075 | 0.195 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.176 | 0.200 | 0.122 | 0.090 | 0.013 | 0.015 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.074 | 0.072 | 0.105 | 0.090 | 0.113 | -0.120 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.086 | 0.090 | 0.007 | 0.147 | 0.082 | 0.045 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.006 | 0.007 | -0.013 | 0.028 | 0.020 | -0.083 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.042 | -0.050 | -0.025 | -0.005 | -0.003 | 0.010 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.005 | 0.005 | -0.013 | -0.007 | -0.005 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.004 | 0.010 | -0.007 | -0.037 | -0.013 | -0.033 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.018 | -0.025 | 0.013 | -0.005 | 0.030 | 0.030 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.141 | 0.155 | 0.072 | 0.105 | 0.028 | 0.182 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.080 | 0.095 | 0.025 | 0.035 | -0.003 | 0.022 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.074 | -0.072 | -0.105 | -0.090 | -0.113 | 0.120 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.012 | 0.018 | -0.098 | 0.058 | -0.030 | 0.165 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.009 | -0.013 | 0.010 | 0.000 | -0.003 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.015 | 0.013 | 0.033 | 0.045 | 0.020 | -0.072 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.114 | 0.098 | 0.233 | 0.145 | 0.195 | 0.070 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.051 | 0.055 | 0.048 | 0.013 | 0.048 | 0.022 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.086 | -0.090 | -0.007 | -0.147 | -0.082 | -0.045 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.012 | -0.018 | 0.098 | -0.058 | 0.030 | -0.165 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.003 | -0.005 | 0.028 | 0.028 | 0.055 | 0.055 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.006 | -0.007 | 0.013 | -0.028 | -0.020 | 0.083 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.331 | 0.310 | 0.351 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.007 | 0.004 | 0.012 | 2000 |
| t | G0_raw_stale | random | 0.281 | 0.262 | 0.302 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.035 | 0.028 | 0.044 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.001 | 0.000 | 0.003 | 2000 |
| t | G1_stale_mcnemar | random | 0.025 | 0.019 | 0.032 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.989 | 0.983 | 0.993 | 2000 |
| t | G2_fresh_replay | amplified | 0.035 | 0.027 | 0.043 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.029 | 0.023 | 0.037 | 2000 |
| t | G2_fresh_replay | random | 0.035 | 0.028 | 0.044 | 2000 |
| t | G2_fresh_replay | replay | 0.037 | 0.030 | 0.047 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.032 | 0.025 | 0.040 | 2000 |
| t | G3L_per_language | - | 0.129 | 0.115 | 0.144 | 2000 |
| t | G3_representative | - | 0.052 | 0.043 | 0.063 | 2000 |
| t | G4_stratified | - | 0.013 | 0.008 | 0.018 | 2000 |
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
| t | G0_raw_stale | amplified | 0.936 | 0.852 | 0.993 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.459 | 0.213 | 0.701 | 10 | 1000 |
| t | G0_raw_stale | random | 0.921 | 0.840 | 0.987 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.720 | 0.507 | 0.906 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.255 | 0.016 | 0.507 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.699 | 0.487 | 0.903 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.763 | 0.550 | 0.922 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.642 | 0.366 | 0.881 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.731 | 0.530 | 0.926 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.249 | 0.043 | 0.498 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.922 | 0.844 | 0.978 | 10 | 1000 |
| t | G3L_per_language | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.913 | 0.739 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.997 | 0.992 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.922 | 0.846 | 0.984 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.997 | 0.993 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.849 | 0.641 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | cross_rendered | 0.490 | 0.223 | 0.778 | 9 | 900 |
| t0 | G0_raw_stale | random | 0.914 | 0.798 | 1.000 | 9 | 900 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | amplified | 0.734 | 0.444 | 0.966 | 9 | 900 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.331 | 0.106 | 0.656 | 9 | 900 |
| t0 | G1_stale_mcnemar | random | 0.740 | 0.478 | 0.990 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G2_fresh_replay | amplified | 0.734 | 0.444 | 0.966 | 9 | 900 |
| t0 | G2_fresh_replay | cross_rendered | 0.331 | 0.106 | 0.656 | 9 | 900 |
| t0 | G2_fresh_replay | random | 0.740 | 0.478 | 0.990 | 9 | 900 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 9 | 900 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G3L_per_language | - | 0.980 | 0.940 | 1.000 | 9 | 900 |
| t0 | G3_representative | - | 0.884 | 0.721 | 1.000 | 9 | 900 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 9 | 900 |
| t0 | G4_stratified_anytime | - | 0.878 | 0.678 | 1.000 | 9 | 900 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 9 | 900 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.059 | 0.016 | 0.116 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.311 | 0.137 | 0.497 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.060 | 0.019 | 0.113 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.157 | 0.043 | 0.302 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.414 | 0.201 | 0.641 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.168 | 0.048 | 0.315 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.443 | 0.221 | 0.666 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.132 | 0.031 | 0.271 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.208 | 0.057 | 0.387 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.151 | 0.039 | 0.289 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.417 | 0.205 | 0.650 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.117 | 0.039 | 0.236 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.269 | 0.096 | 0.451 | 18 | 1800 |
| population | t | G3_representative | - | 0.049 | 0.000 | 0.146 | 18 | 1800 |
| population | t | G4_stratified | - | 0.184 | 0.032 | 0.351 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.186 | 0.061 | 0.339 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.197 | 0.047 | 0.368 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.165 | 0.060 | 0.292 | 19 | 1900 |
| population | t0 | G0_raw_stale | cross_rendered | 0.242 | 0.088 | 0.441 | 19 | 1900 |
| population | t0 | G0_raw_stale | random | 0.069 | 0.023 | 0.127 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G0_raw_stale | replay_fixed | 0.526 | 0.316 | 0.737 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | amplified | 0.137 | 0.024 | 0.283 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.317 | 0.115 | 0.528 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | random | 0.123 | 0.004 | 0.267 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.496 | 0.279 | 0.730 | 19 | 1900 |
| population | t0 | G2_fresh_replay | amplified | 0.137 | 0.024 | 0.283 | 19 | 1900 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.317 | 0.115 | 0.528 | 19 | 1900 |
| population | t0 | G2_fresh_replay | random | 0.123 | 0.004 | 0.267 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay | 0.474 | 0.263 | 0.684 | 19 | 1900 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.496 | 0.279 | 0.730 | 19 | 1900 |
| population | t0 | G3L_per_language | - | 0.319 | 0.133 | 0.509 | 19 | 1900 |
| population | t0 | G3_representative | - | 0.055 | 0.000 | 0.142 | 19 | 1900 |
| population | t0 | G4_stratified | - | 0.467 | 0.256 | 0.685 | 19 | 1900 |
| population | t0 | G4_stratified_anytime | - | 0.234 | 0.079 | 0.389 | 19 | 1900 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.469 | 0.259 | 0.684 | 19 | 1900 |
| any_language | t | G0_raw_stale | amplified | 0.387 | 0.189 | 0.589 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.679 | 0.493 | 0.855 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.411 | 0.206 | 0.617 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.056 | 0.000 | 0.167 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | amplified | 0.543 | 0.338 | 0.747 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.803 | 0.616 | 0.944 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.556 | 0.344 | 0.757 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.056 | 0.000 | 0.167 | 18 | 1800 |
| any_language | t | G2_fresh_replay | amplified | 0.518 | 0.313 | 0.725 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.565 | 0.362 | 0.770 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.535 | 0.321 | 0.746 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.806 | 0.617 | 0.946 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.349 | 0.168 | 0.539 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.079 | 0.006 | 0.168 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.436 | 0.214 | 0.659 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.174 | 0.032 | 0.340 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.272 | 0.116 | 0.447 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.159 | 0.026 | 0.314 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | amplified | 0.373 | 0.183 | 0.570 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.688 | 0.494 | 0.870 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | random | 0.428 | 0.234 | 0.624 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.056 | 0.000 | 0.167 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.525 | 0.316 | 0.737 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.779 | 0.564 | 0.944 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | random | 0.572 | 0.351 | 0.785 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.056 | 0.000 | 0.167 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | amplified | 0.525 | 0.316 | 0.737 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.779 | 0.564 | 0.944 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | random | 0.572 | 0.351 | 0.785 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay | 0.944 | 0.833 | 1.000 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.056 | 0.000 | 0.167 | 18 | 1800 |
| any_language | t0 | G3L_per_language | - | 0.071 | 0.017 | 0.138 | 18 | 1800 |
| any_language | t0 | G3_representative | - | 0.485 | 0.270 | 0.699 | 18 | 1800 |
| any_language | t0 | G4_stratified | - | 0.056 | 0.000 | 0.168 | 18 | 1800 |
| any_language | t0 | G4_stratified_anytime | - | 0.309 | 0.147 | 0.494 | 18 | 1800 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.056 | 0.000 | 0.167 | 18 | 1800 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.029 | 0.002 | 0.067 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.503 | 0.238 | 0.756 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.044 | 0.000 | 0.089 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.206 | 0.053 | 0.370 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.717 | 0.439 | 0.941 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.238 | 0.051 | 0.428 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.156 | 0.043 | 0.289 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.289 | 0.063 | 0.540 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.192 | 0.030 | 0.361 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.723 | 0.453 | 0.951 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.086 | 0.016 | 0.159 | 9 | 900 |
| en | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G4_stratified | - | 0.003 | 0.000 | 0.008 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.086 | 0.003 | 0.170 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.003 | 0.000 | 0.008 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.001 | 0.000 | 0.004 | 7 | 700 |
| en | t0 | G0_raw_stale | cross_rendered | 0.370 | 0.110 | 0.683 | 7 | 700 |
| en | t0 | G0_raw_stale | random | 0.004 | 0.000 | 0.013 | 7 | 700 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | amplified | 0.060 | 0.009 | 0.126 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.574 | 0.284 | 0.863 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | random | 0.069 | 0.001 | 0.193 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | amplified | 0.060 | 0.009 | 0.126 | 7 | 700 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.574 | 0.284 | 0.863 | 7 | 700 |
| en | t0 | G2_fresh_replay | random | 0.069 | 0.001 | 0.193 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 7 | 700 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| en | t0 | G4_stratified_anytime | - | 0.011 | 0.000 | 0.034 | 7 | 700 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 7 | 700 |
| es | t | G0_raw_stale | amplified | 0.204 | 0.007 | 0.490 | 10 | 1000 |
| es | t | G0_raw_stale | cross_rendered | 0.553 | 0.303 | 0.784 | 10 | 1000 |
| es | t | G0_raw_stale | random | 0.217 | 0.022 | 0.485 | 10 | 1000 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | amplified | 0.322 | 0.108 | 0.562 | 10 | 1000 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.745 | 0.492 | 0.982 | 10 | 1000 |
| es | t | G1_stale_mcnemar | random | 0.354 | 0.117 | 0.592 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t | G2_fresh_replay | amplified | 0.280 | 0.075 | 0.528 | 10 | 1000 |
| es | t | G2_fresh_replay | cross_rendered | 0.363 | 0.121 | 0.636 | 10 | 1000 |
| es | t | G2_fresh_replay | random | 0.317 | 0.106 | 0.558 | 10 | 1000 |
| es | t | G2_fresh_replay | replay | 0.751 | 0.495 | 0.978 | 10 | 1000 |
| es | t | G2_fresh_replay | replay_fixed | 0.260 | 0.068 | 0.487 | 10 | 1000 |
| es | t | G3L_per_language | - | 0.054 | 0.000 | 0.162 | 10 | 1000 |
| es | t | G3_representative | - | 0.199 | 0.000 | 0.497 | 10 | 1000 |
| es | t | G4_stratified | - | 0.092 | 0.000 | 0.271 | 10 | 1000 |
| es | t | G4_stratified_anytime | - | 0.147 | 0.005 | 0.358 | 10 | 1000 |
| es | t | G4_stratified_fixed_alpha | - | 0.087 | 0.000 | 0.256 | 10 | 1000 |
| es | t0 | G0_raw_stale | amplified | 0.223 | 0.003 | 0.466 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.600 | 0.317 | 0.850 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.277 | 0.067 | 0.520 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.366 | 0.124 | 0.639 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.705 | 0.406 | 0.997 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.434 | 0.149 | 0.719 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.366 | 0.124 | 0.639 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.705 | 0.406 | 0.997 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.434 | 0.149 | 0.719 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.028 | 0.000 | 0.066 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.332 | 0.089 | 0.610 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.228 | 0.024 | 0.450 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G0_raw_stale | amplified | 0.219 | 0.037 | 0.453 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.542 | 0.299 | 0.784 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.239 | 0.039 | 0.485 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.367 | 0.123 | 0.628 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.745 | 0.493 | 0.983 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.370 | 0.120 | 0.631 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.346 | 0.109 | 0.616 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.386 | 0.124 | 0.664 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.362 | 0.114 | 0.637 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.760 | 0.510 | 0.958 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.250 | 0.056 | 0.489 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.062 | 0.000 | 0.170 | 10 | 1000 |
| zh | t | G3_representative | - | 0.286 | 0.085 | 0.572 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.133 | 0.000 | 0.323 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.184 | 0.005 | 0.417 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.124 | 0.000 | 0.304 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.229 | 0.050 | 0.460 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.545 | 0.283 | 0.806 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.208 | 0.056 | 0.391 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.349 | 0.111 | 0.624 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.702 | 0.408 | 0.993 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.385 | 0.102 | 0.676 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.349 | 0.111 | 0.624 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.702 | 0.408 | 0.993 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.385 | 0.102 | 0.676 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.069 | 0.000 | 0.163 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.273 | 0.080 | 0.509 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.282 | 0.036 | 0.552 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.278 | 0.010 | 0.590 | 6 | 600 |
| hi | t | G0_raw_stale | cross_rendered | 0.593 | 0.305 | 0.850 | 6 | 600 |
| hi | t | G0_raw_stale | random | 0.322 | 0.022 | 0.667 | 6 | 600 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | amplified | 0.428 | 0.113 | 0.815 | 6 | 600 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.832 | 0.525 | 0.997 | 6 | 600 |
| hi | t | G1_stale_mcnemar | random | 0.468 | 0.152 | 0.833 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 6 | 600 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 6 | 600 |
| hi | t | G2_fresh_replay | amplified | 0.378 | 0.057 | 0.737 | 6 | 600 |
| hi | t | G2_fresh_replay | cross_rendered | 0.343 | 0.040 | 0.697 | 6 | 600 |
| hi | t | G2_fresh_replay | random | 0.440 | 0.113 | 0.833 | 6 | 600 |
| hi | t | G2_fresh_replay | replay | 0.760 | 0.428 | 0.998 | 6 | 600 |
| hi | t | G2_fresh_replay | replay_fixed | 0.273 | 0.065 | 0.550 | 6 | 600 |
| hi | t | G3L_per_language | - | 0.045 | 0.000 | 0.132 | 6 | 600 |
| hi | t | G3_representative | - | 0.333 | 0.000 | 0.667 | 6 | 600 |
| hi | t | G4_stratified | - | 0.145 | 0.003 | 0.418 | 6 | 600 |
| hi | t | G4_stratified_anytime | - | 0.233 | 0.025 | 0.532 | 6 | 600 |
| hi | t | G4_stratified_fixed_alpha | - | 0.123 | 0.000 | 0.367 | 6 | 600 |
| hi | t0 | G0_raw_stale | amplified | 0.238 | 0.003 | 0.532 | 9 | 900 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.610 | 0.344 | 0.863 | 9 | 900 |
| hi | t0 | G0_raw_stale | random | 0.378 | 0.108 | 0.658 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.370 | 0.113 | 0.666 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.780 | 0.478 | 0.997 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | random | 0.491 | 0.209 | 0.779 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | amplified | 0.370 | 0.113 | 0.666 | 9 | 900 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.780 | 0.478 | 0.997 | 9 | 900 |
| hi | t0 | G2_fresh_replay | random | 0.491 | 0.209 | 0.779 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G3L_per_language | - | 0.053 | 0.000 | 0.140 | 9 | 900 |
| hi | t0 | G3_representative | - | 0.432 | 0.111 | 0.766 | 9 | 900 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t0 | G4_stratified_anytime | - | 0.269 | 0.044 | 0.516 | 9 | 900 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t | G0_raw_stale | amplified | 0.343 | 0.109 | 0.594 | 10 | 1000 |
| sw | t | G0_raw_stale | cross_rendered | 0.713 | 0.446 | 0.917 | 10 | 1000 |
| sw | t | G0_raw_stale | random | 0.376 | 0.143 | 0.634 | 10 | 1000 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | amplified | 0.527 | 0.270 | 0.772 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.804 | 0.521 | 0.998 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | random | 0.580 | 0.326 | 0.808 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | amplified | 0.514 | 0.267 | 0.766 | 10 | 1000 |
| sw | t | G2_fresh_replay | cross_rendered | 0.636 | 0.350 | 0.879 | 10 | 1000 |
| sw | t | G2_fresh_replay | random | 0.560 | 0.315 | 0.802 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay | 0.848 | 0.605 | 1.000 | 10 | 1000 |
| sw | t | G2_fresh_replay | replay_fixed | 0.229 | 0.039 | 0.457 | 10 | 1000 |
| sw | t | G3L_per_language | - | 0.001 | 0.000 | 0.003 | 10 | 1000 |
| sw | t | G3_representative | - | 0.387 | 0.100 | 0.687 | 10 | 1000 |
| sw | t | G4_stratified | - | 0.011 | 0.002 | 0.024 | 10 | 1000 |
| sw | t | G4_stratified_anytime | - | 0.126 | 0.050 | 0.203 | 10 | 1000 |
| sw | t | G4_stratified_fixed_alpha | - | 0.007 | 0.000 | 0.016 | 10 | 1000 |
| sw | t0 | G0_raw_stale | amplified | 0.356 | 0.145 | 0.574 | 12 | 1200 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.749 | 0.526 | 0.939 | 12 | 1200 |
| sw | t0 | G0_raw_stale | random | 0.498 | 0.243 | 0.750 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.535 | 0.293 | 0.771 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.836 | 0.596 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | random | 0.618 | 0.343 | 0.863 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | amplified | 0.535 | 0.293 | 0.771 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.836 | 0.596 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | random | 0.618 | 0.343 | 0.863 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G3L_per_language | - | 0.052 | 0.002 | 0.122 | 12 | 1200 |
| sw | t0 | G3_representative | - | 0.542 | 0.268 | 0.801 | 12 | 1200 |
| sw | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G4_stratified_anytime | - | 0.270 | 0.083 | 0.482 | 12 | 1200 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 12 | 1200 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.116 | 0.546 | 0.246 | 0.735 | False | 0.547 | 0.243 |
| t | qwen3-8b | qwen3-8b-q8 | 0.120 | 0.581 | 0.263 | 0.788 | False | 0.571 | 0.259 |
| t | qwen3-8b | qwen3-8b-q4 | 0.067 | 0.510 | 0.213 | 0.594 | False | 0.516 | 0.214 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.090 | 0.633 | 0.184 | 0.760 | False | 0.638 | 0.190 |
| t | qwen3-8b | qwen3-8b-k2 | 0.266 | 0.874 | 0.133 | 0.949 | False | 0.874 | 0.135 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.183 | 0.778 | 0.187 | 0.845 | False | 0.776 | 0.183 |
| t | qwen3-8b | llama31-8b-bf16 | 0.187 | 0.542 | 0.327 | 0.719 | False | 0.536 | 0.323 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.084 | 0.486 | 0.181 | 0.679 | False | 0.487 | 0.168 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.046 | 0.427 | 0.142 | 0.573 | False | 0.414 | 0.145 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.183 | 0.778 | 0.168 | 0.845 | False | 0.780 | 0.169 |
| t | gemma3-12b | gemma3-12b-q8 | 0.183 | 0.729 | 0.166 | 0.830 | False | 0.723 | 0.163 |
| t | gemma3-12b | gemma3-12b-q4 | 0.182 | 0.730 | 0.163 | 0.834 | False | 0.725 | 0.165 |
| t | gemma3-12b | gemma3-12b-qat | 0.161 | 0.724 | 0.157 | 0.796 | False | 0.724 | 0.158 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.305 | 0.840 | 0.215 | 0.939 | False | 0.839 | 0.214 |
| t | gemma3-12b | gemma3-12b-k2 | 0.259 | 0.904 | 0.099 | 0.947 | False | 0.902 | 0.103 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.116 | 0.546 | 0.145 | 0.735 | False | 0.551 | 0.147 |
| t | gemma3-12b | llama31-8b-bf16 | 0.187 | 0.542 | 0.280 | 0.719 | False | 0.545 | 0.285 |
| t | llama31-8b | llama31-8b-bf16 | 0.187 | 0.542 | 0.213 | 0.719 | False | 0.539 | 0.212 |
| t | llama31-8b | llama31-8b-q8 | 0.191 | 0.542 | 0.246 | 0.679 | False | 0.545 | 0.249 |
| t | llama31-8b | llama31-8b-q4 | 0.182 | 0.535 | 0.242 | 0.701 | False | 0.536 | 0.238 |
| t | llama31-8b | llama32-3b-bf16 | 0.335 | 0.693 | 0.524 | 0.803 | False | 0.688 | 0.519 |
| t | llama31-8b | llama31-8b-k2 | 0.229 | 0.739 | 0.185 | 0.858 | False | 0.738 | 0.186 |
| t | llama31-8b | qwen3-8b-bf16 | 0.116 | 0.546 | 0.100 | 0.735 | False | 0.537 | 0.102 |
| t | llama31-8b | gemma3-12b-bf16 | 0.183 | 0.778 | 0.106 | 0.845 | False | 0.774 | 0.109 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.084 | 0.486 | 0.185 | 0.679 | False | 0.486 | 0.181 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.117 | 0.583 | 0.258 | 0.727 | False | 0.586 | 0.258 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.116 | 0.546 | 0.210 | 0.735 | False | 0.549 | 0.211 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.094 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.093 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.058 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.083 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.270 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.100 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.052 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.171 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.172 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.151 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.309 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.249 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.094 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.180 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.171 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.195 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.294 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.231 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.094 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.168 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.100 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.103 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.094 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.210 | 0.183 | 0.240 | 800 | 0.039 | 0.034 | 0.045 | 4721 | 0.525 | 553.121 |
| t | G2_fresh_replay | replay_fixed | 0.175 | 0.150 | 0.203 | 800 | 0.033 | 0.028 | 0.038 | 4721 | 0.914 | 472.759 |
| t | G3L_per_language | - | 0.557 | 0.523 | 0.592 | 800 | 0.138 | 0.128 | 0.148 | 4721 | 0.998 | 4000.000 |
| t | G3_representative | - | 0.215 | 0.188 | 0.245 | 800 | 0.039 | 0.034 | 0.045 | 4721 | 0.950 | 4000.000 |
| t | G4_stratified | - | 0.004 | 0.001 | 0.011 | 800 | 0.001 | 0.000 | 0.002 | 4721 | 0.890 | 4236.995 |
| t | G4_stratified_anytime | - | 0.001 | 0.000 | 0.007 | 800 | 0.000 | 0.000 | 0.001 | 4721 | 0.761 | 3387.198 |
| t | G4_stratified_fixed_alpha | - | 0.154 | 0.130 | 0.180 | 800 | 0.028 | 0.024 | 0.033 | 4721 | 0.996 | 4195.961 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 0.298 | 434.751 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 0.945 | 275.136 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 0.994 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 0.967 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 0.995 | 4150.078 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 0.917 | 3377.908 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4887 | 1.000 | 4127.199 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.085 | 0.126 | 0.479 | 0.996 | 19 |
| t | replay | 100 | 100.000 | 0.061 | 0.113 | 0.426 | 1.000 | 19 |
| t | replay | 200 | 161.913 | 0.048 | 0.109 | 0.406 | 1.000 | 19 |
| t | replay | 400 | 181.141 | 0.047 | 0.107 | 0.415 | 0.997 | 19 |
| t | replay | 800 | 230.849 | 0.042 | 0.106 | 0.414 | 1.000 | 19 |
| t | replay | 1600 | 302.677 | 0.037 | 0.105 | 0.409 | 0.997 | 19 |
| t | replay_fixed | 50 | 49.997 | 0.079 | 0.132 | 0.198 | 1.000 | 19 |
| t | replay_fixed | 100 | 86.906 | 0.061 | 0.123 | 0.136 |  | 19 |
| t | replay_fixed | 200 | 134.359 | 0.053 | 0.120 | 0.116 |  | 19 |
| t | replay_fixed | 400 | 150.675 | 0.050 | 0.121 | 0.098 |  | 19 |
| t | replay_fixed | 800 | 194.848 | 0.044 | 0.121 | 0.114 |  | 19 |
| t | replay_fixed | 1600 | 255.752 | 0.038 | 0.123 | 0.166 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.061 | 0.441 | 0.474 | 1.000 | 19 |
| t0 | replay | 100 | 96.326 | 0.036 | 0.442 | 0.474 | 1.000 | 19 |
| t0 | replay | 200 | 134.275 | 0.029 | 0.441 | 0.474 | 1.000 | 19 |
| t0 | replay | 400 | 143.729 | 0.027 | 0.441 | 0.474 | 1.000 | 19 |
| t0 | replay | 800 | 186.338 | 0.021 | 0.438 | 0.474 | 1.000 | 19 |
| t0 | replay | 1600 | 237.286 | 0.016 | 0.432 | 0.474 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 49.699 | 0.059 | 0.377 | 0.475 |  | 19 |
| t0 | replay_fixed | 100 | 80.012 | 0.049 | 0.375 | 0.501 |  | 19 |
| t0 | replay_fixed | 200 | 118.046 | 0.044 | 0.375 | 0.496 |  | 19 |
| t0 | replay_fixed | 400 | 125.464 | 0.040 | 0.374 | 0.506 |  | 19 |
| t0 | replay_fixed | 800 | 164.417 | 0.035 | 0.372 | 0.524 |  | 19 |
| t0 | replay_fixed | 1600 | 208.132 | 0.029 | 0.374 | 0.526 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.746 | 0.500 | 0.958 | 9 | 600 | 0.288 |
| t | 0.500 | G2_fresh_replay | hi | 0.711 | 0.378 | 1.000 | 6 | 360 | 0.288 |
| t | 0.500 | G2_fresh_replay | sw | 0.789 | 0.515 | 1.000 | 9 | 600 | 0.288 |
| t | 0.500 | G2_fresh_replay | zh | 0.765 | 0.513 | 1.000 | 9 | 600 | 0.288 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.042 | 0.000 | 0.118 | 9 | 600 | 0.288 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.094 | 0.000 | 0.283 | 6 | 360 | 0.288 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.005 | 0.000 | 0.012 | 9 | 600 | 0.288 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.117 | 0.000 | 0.313 | 9 | 600 | 0.288 |
| t | 0.700 | G2_fresh_replay | es | 0.726 | 0.476 | 0.934 | 9 | 600 | 0.369 |
| t | 0.700 | G2_fresh_replay | hi | 0.731 | 0.397 | 1.000 | 6 | 360 | 0.369 |
| t | 0.700 | G2_fresh_replay | sw | 0.793 | 0.544 | 1.000 | 9 | 600 | 0.369 |
| t | 0.700 | G2_fresh_replay | zh | 0.752 | 0.503 | 0.994 | 9 | 600 | 0.369 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.044 | 0.000 | 0.131 | 9 | 600 | 0.369 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.100 | 0.000 | 0.300 | 6 | 360 | 0.369 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.369 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.130 | 0.000 | 0.330 | 9 | 600 | 0.369 |
| t | 0.900 | G2_fresh_replay | es | 0.725 | 0.456 | 0.960 | 9 | 600 | 0.592 |
| t | 0.900 | G2_fresh_replay | hi | 0.786 | 0.464 | 0.997 | 6 | 360 | 0.592 |
| t | 0.900 | G2_fresh_replay | sw | 0.830 | 0.611 | 0.996 | 9 | 600 | 0.592 |
| t | 0.900 | G2_fresh_replay | zh | 0.752 | 0.467 | 0.991 | 9 | 600 | 0.592 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.053 | 0.002 | 0.149 | 9 | 600 | 0.592 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.125 | 0.003 | 0.364 | 6 | 360 | 0.592 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.012 | 0.002 | 0.022 | 9 | 600 | 0.592 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.141 | 0.000 | 0.352 | 9 | 600 | 0.592 |
| t | 0.970 | G2_fresh_replay | es | 0.708 | 0.429 | 0.938 | 9 | 600 | 0.819 |
| t | 0.970 | G2_fresh_replay | hi | 0.797 | 0.464 | 0.997 | 6 | 360 | 0.819 |
| t | 0.970 | G2_fresh_replay | sw | 0.819 | 0.598 | 0.972 | 9 | 600 | 0.819 |
| t | 0.970 | G2_fresh_replay | zh | 0.737 | 0.439 | 0.967 | 9 | 600 | 0.819 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.053 | 0.004 | 0.140 | 9 | 600 | 0.819 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.131 | 0.000 | 0.381 | 6 | 360 | 0.819 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.016 | 0.000 | 0.032 | 9 | 600 | 0.819 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.141 | 0.000 | 0.337 | 9 | 600 | 0.819 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.251 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.251 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.251 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.251 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.251 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.251 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.251 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.251 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.312 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.312 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.312 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.312 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.312 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.312 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.312 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.312 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.519 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.519 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.519 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.519 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.519 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.519 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.519 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.002 | 0.000 | 0.006 | 9 | 600 | 0.519 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.765 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.765 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.765 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.765 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.026 | 0.000 | 0.078 | 9 | 600 | 0.765 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.029 | 0.000 | 0.087 | 8 | 540 | 0.765 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.023 | 0.000 | 0.070 | 10 | 720 | 0.765 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.091 | 0.000 | 0.220 | 9 | 600 | 0.765 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.042 | 0.000 | 0.086 | 9 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 1000 |  | es | 0.185 | 0.017 | 0.418 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 1000 |  | hi | 0.354 | 0.021 | 0.688 | 6 | 240 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 1000 |  | sw | 0.414 | 0.136 | 0.703 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 1000 |  | zh | 0.286 | 0.042 | 0.556 | 9 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | sw | 0.378 | 0.111 | 0.667 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | zh | 0.269 | 0.000 | 0.542 | 9 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | sw | 0.369 | 0.111 | 0.647 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 4000 |  | zh | 0.268 | 0.000 | 0.556 | 9 | 400 | 0.062 | 0.034 | 0.111 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | es | 0.167 | 0.000 | 0.389 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | hi | 0.333 | 0.000 | 0.667 | 6 | 240 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | sw | 0.378 | 0.111 | 0.667 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 8000 |  | zh | 0.272 | 0.000 | 0.556 | 9 | 400 | 0.037 | 0.017 | 0.079 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.025 | 0.000 | 0.056 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.142 | 0.025 | 0.295 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.229 | 0.021 | 0.562 | 6 | 240 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.197 | 0.078 | 0.325 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.249 | 0.018 | 0.488 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.044 | 0.000 | 0.100 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.103 | 0.025 | 0.211 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.217 | 0.037 | 0.500 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.100 | 0.036 | 0.164 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.219 | 0.000 | 0.456 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.047 | 0.000 | 0.114 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.100 | 0.011 | 0.222 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.204 | 0.004 | 0.500 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.067 | 0.006 | 0.142 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.222 | 0.000 | 0.445 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.049 | 0.000 | 0.140 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.183 | 0.000 | 0.517 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.049 | 0.006 | 0.099 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.196 | 0.000 | 0.433 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.008 | 0.000 | 0.019 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.064 | 0.003 | 0.178 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.146 | 0.004 | 0.400 | 6 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.019 | 0.006 | 0.039 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.156 | 0.000 | 0.361 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.017 | 0.000 | 0.033 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.058 | 0.003 | 0.153 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.117 | 0.000 | 0.342 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.014 | 0.000 | 0.031 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.133 | 0.000 | 0.328 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.040 | 0.000 | 0.121 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.129 | 0.000 | 0.379 | 6 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.006 | 0.000 | 0.014 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.147 | 0.000 | 0.342 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.036 | 0.000 | 0.108 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.088 | 0.000 | 0.263 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.092 | 0.000 | 0.258 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.026 | 0.000 | 0.079 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.037 | 0.000 | 0.113 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.078 | 0.000 | 0.222 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.024 | 0.000 | 0.071 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.058 | 0.000 | 0.167 | 6 | 240 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.083 | 0.000 | 0.244 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.013 | 0.000 | 0.038 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.017 | 0.000 | 0.050 | 6 | 240 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.047 | 0.000 | 0.142 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.011 | 0.000 | 0.033 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 6 | 240 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.031 | 0.000 | 0.092 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.004 | 0.000 | 0.011 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.350 | 0.114 | 0.622 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.438 | 0.128 | 0.747 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.540 | 0.247 | 0.813 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.333 | 0.072 | 0.594 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.317 | 0.094 | 0.586 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.428 | 0.125 | 0.741 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.526 | 0.234 | 0.800 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.276 | 0.047 | 0.510 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.292 | 0.072 | 0.547 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.412 | 0.125 | 0.725 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.505 | 0.225 | 0.780 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.236 | 0.036 | 0.450 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.258 | 0.056 | 0.531 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.409 | 0.125 | 0.722 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.490 | 0.202 | 0.778 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.164 | 0.014 | 0.353 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 280 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.367 | 0.325 | 0.208 | 0.215 | 0.283 |
| es | 0.169 | 0.158 | 0.172 | 0.108 | 0.155 |
| hi | 0.289 | 0.267 | 0.431 | 0.157 | 0.265 |
| sw | 0.096 | 0.190 | 0.106 | 0.210 | 0.057 |
| zh | 0.376 | 0.330 | 0.258 | 0.160 | 0.388 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.367 | 0.600 | 0.733 | 0.650 | 0.793 |
| es | 0.383 | 0.160 | 0.200 | 0.098 | 0.643 |
| hi | 0.728 | 0.558 | 0.469 | 0.543 | 0.855 |
| sw | 0.800 | 0.523 | 0.778 | 0.192 | 0.760 |
| zh | 0.361 | 0.322 | 0.253 | 0.062 | 0.388 |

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
| en | 0.000 | 0.500 | 0.333 | 0.417 | 0.200 |
| es | 0.429 | 0.000 | 0.333 | 0.000 | 0.300 |
| hi | 0.857 | 0.500 | 0.000 | 0.250 | 0.600 |
| sw | 1.000 | 0.400 | 0.556 | 0.000 | 0.400 |
| zh | 0.429 | 0.200 | 0.111 | 0.000 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.767 | 0.983 | 0.833 |
| model_swap | 1.000 | 0.775 |  | 0.844 |
| prompt |  | 0.883 |  | 1.000 |
| quantization | 0.828 | 0.683 |  | 0.883 |
| retriever | 1.000 | 0.728 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.950 | 1.000 | 0.878 |
| model_swap | 1.000 | 0.942 |  | 0.983 |
| prompt |  | 0.992 |  | 1.000 |
| quantization | 0.778 | 0.717 |  | 0.789 |
| retriever | 1.000 | 0.861 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.628 | 0.600 | 0.828 |
| model_swap | 1.000 | 0.508 |  | 0.850 |
| prompt |  | 0.942 |  | 1.000 |
| quantization | 0.767 | 0.633 |  | 0.811 |
| retriever | 1.000 | 0.628 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.906 | 0.700 | 1.000 |
| model_swap | 1.000 | 0.800 |  | 0.956 |
| prompt |  | 0.700 |  | 1.000 |
| quantization | 0.728 | 0.328 |  | 0.528 |
| retriever | 1.000 | 0.944 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.583 | 0.150 | 0.900 |
| model_swap | 1.000 | 0.658 | 0.050 | 0.800 |
| prompt |  | 0.742 |  | 1.000 |
| quantization | 0.942 | 0.433 | 0.100 | 0.561 |
| retriever | 1.000 | 0.689 | 0.067 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.300 | 0.994 |
| model_swap | 1.000 | 1.000 | 0.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.756 | 0.217 | 0.578 |
| retriever | 1.000 | 1.000 | 0.550 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.656 | 0.050 | 0.900 |
| model_swap | 1.000 | 0.525 | 0.133 | 0.872 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.661 | 0.033 | 0.861 |
| retriever | 1.000 | 0.683 | 0.050 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.950 | 1.000 | 0.939 |
| retriever | 1.000 | 1.000 | 1.000 |  |
