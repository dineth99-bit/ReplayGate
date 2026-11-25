# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.005 | 0.006 | 0.002 | 0.001 | -0.010 | 0.017 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.041 | -0.053 | 0.026 | -0.003 | -0.024 | 0.050 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.009 | -0.020 | -0.036 | 0.007 | 0.196 | 0.112 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.161 | 0.187 | 0.095 | 0.091 | -0.015 | -0.049 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.067 | 0.070 | 0.100 | 0.063 | 0.095 | -0.216 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.090 | 0.089 | 0.084 | 0.158 | 0.124 | -0.122 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.019 | -0.022 | -0.019 | 0.028 | 0.083 | -0.255 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.054 | -0.063 | -0.024 | 0.001 | -0.043 | 0.004 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.003 | 0.001 | 0.007 | -0.006 | 0.021 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.001 | 0.006 | -0.011 | -0.019 | -0.016 | -0.040 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.006 | -0.027 | 0.015 | 0.019 | 0.218 | 0.236 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.174 | 0.155 | 0.241 | 0.134 | 0.421 | 0.309 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.085 | 0.086 | 0.022 | 0.136 | -0.006 | 0.294 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.067 | -0.070 | -0.100 | -0.063 | -0.095 | 0.216 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.023 | 0.019 | -0.016 | 0.095 | 0.029 | 0.094 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.006 | 0.007 | -0.004 | 0.015 | -0.010 | -0.005 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.005 | -0.001 | 0.011 | 0.105 | -0.018 | -0.036 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.158 | 0.120 | 0.247 | 0.249 | 0.536 | 0.269 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.037 | 0.041 | 0.024 | 0.018 | 0.005 | 0.040 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.090 | -0.089 | -0.084 | -0.158 | -0.124 | 0.122 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.023 | -0.019 | 0.016 | -0.095 | -0.029 | -0.094 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.047 | 0.046 | 0.033 | 0.039 | 0.106 | 0.042 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.019 | 0.022 | 0.019 | -0.028 | -0.083 | 0.255 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.000 | 0.000 | 0.000 | -0.003 | -0.028 | 0.040 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.039 | -0.052 | 0.030 | -0.005 | -0.015 | 0.080 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | -0.000 | -0.018 | -0.035 | 0.010 | 0.327 | 0.138 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.174 | 0.200 | 0.125 | 0.090 | 0.005 | -0.055 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.072 | 0.072 | 0.100 | 0.090 | 0.110 | -0.207 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.088 | 0.098 | 0.005 | 0.147 | 0.077 | -0.125 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | 0.006 | 0.010 | -0.018 | 0.028 | 0.070 | -0.255 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-bf16-fix | prompt | -0.043 | -0.050 | -0.028 | -0.005 | -0.007 | 0.003 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.003 | 0.005 | 0.005 | -0.013 | -0.007 | 0.005 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.006 | 0.013 | -0.007 | -0.037 | 0.003 | -0.045 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | -0.005 | -0.025 | 0.013 | -0.005 | 0.231 | 0.242 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.185 | 0.172 | 0.240 | 0.107 | 0.362 | 0.325 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.092 | 0.095 | 0.025 | 0.147 | 0.000 | 0.282 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.072 | -0.072 | -0.100 | -0.090 | -0.110 | 0.207 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.016 | 0.025 | -0.095 | 0.058 | -0.033 | 0.083 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.009 | -0.013 | 0.015 | 0.000 | 0.000 | 0.013 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.011 | 0.005 | 0.037 | 0.072 | 0.030 | -0.083 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.144 | 0.115 | 0.247 | 0.150 | 0.454 | 0.245 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.045 | 0.048 | 0.048 | 0.015 | 0.062 | 0.010 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.088 | -0.098 | -0.005 | -0.147 | -0.077 | 0.125 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.016 | -0.025 | 0.095 | -0.058 | 0.033 | -0.083 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | 0.018 | 0.007 | 0.028 | 0.030 | 0.175 | 0.048 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | -0.006 | -0.010 | 0.018 | -0.028 | -0.070 | 0.255 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | amplified | 0.322 | 0.302 | 0.343 | 2000 |
| t | G0_raw_stale | cross_rendered | 0.004 | 0.002 | 0.008 | 2000 |
| t | G0_raw_stale | random | 0.271 | 0.252 | 0.291 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 0.998 | 1.000 | 2000 |
| t | G1_stale_mcnemar | amplified | 0.030 | 0.024 | 0.039 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.034 | 0.026 | 0.042 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.996 | 0.991 | 0.998 | 2000 |
| t | G2_fresh_replay | amplified | 0.040 | 0.032 | 0.050 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.042 | 0.034 | 0.052 | 2000 |
| t | G2_fresh_replay | random | 0.032 | 0.025 | 0.041 | 2000 |
| t | G2_fresh_replay | replay | 0.039 | 0.031 | 0.048 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.029 | 0.022 | 0.037 | 2000 |
| t | G3L_per_language | - | 0.145 | 0.131 | 0.162 | 2000 |
| t | G3_representative | - | 0.036 | 0.029 | 0.045 | 2000 |
| t | G4_stratified | - | 0.015 | 0.011 | 0.021 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.006 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.033 | 0.026 | 0.042 | 2000 |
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
| t | G0_raw_stale | amplified | 0.897 | 0.808 | 0.978 | 10 | 1000 |
| t | G0_raw_stale | cross_rendered | 0.492 | 0.246 | 0.747 | 10 | 1000 |
| t | G0_raw_stale | random | 0.927 | 0.855 | 0.988 | 10 | 1000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G1_stale_mcnemar | amplified | 0.669 | 0.458 | 0.890 | 10 | 1000 |
| t | G1_stale_mcnemar | cross_rendered | 0.336 | 0.097 | 0.620 | 10 | 1000 |
| t | G1_stale_mcnemar | random | 0.698 | 0.474 | 0.904 | 10 | 1000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t | G2_fresh_replay | amplified | 0.695 | 0.467 | 0.909 | 10 | 1000 |
| t | G2_fresh_replay | cross_rendered | 0.684 | 0.437 | 0.911 | 10 | 1000 |
| t | G2_fresh_replay | random | 0.730 | 0.518 | 0.918 | 10 | 1000 |
| t | G2_fresh_replay | replay | 0.295 | 0.091 | 0.530 | 10 | 1000 |
| t | G2_fresh_replay | replay_fixed | 0.982 | 0.964 | 0.996 | 10 | 1000 |
| t | G3L_per_language | - | 0.998 | 0.995 | 1.000 | 10 | 1000 |
| t | G3_representative | - | 0.929 | 0.793 | 1.000 | 10 | 1000 |
| t | G4_stratified | - | 0.995 | 0.987 | 1.000 | 10 | 1000 |
| t | G4_stratified_anytime | - | 0.916 | 0.800 | 0.999 | 10 | 1000 |
| t | G4_stratified_fixed_alpha | - | 0.996 | 0.990 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | amplified | 0.804 | 0.623 | 0.976 | 10 | 1000 |
| t0 | G0_raw_stale | cross_rendered | 0.493 | 0.236 | 0.783 | 10 | 1000 |
| t0 | G0_raw_stale | random | 0.887 | 0.776 | 0.990 | 10 | 1000 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G1_stale_mcnemar | amplified | 0.608 | 0.340 | 0.875 | 10 | 1000 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.387 | 0.110 | 0.681 | 10 | 1000 |
| t0 | G1_stale_mcnemar | random | 0.669 | 0.410 | 0.907 | 10 | 1000 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G2_fresh_replay | amplified | 0.608 | 0.340 | 0.875 | 10 | 1000 |
| t0 | G2_fresh_replay | cross_rendered | 0.387 | 0.110 | 0.681 | 10 | 1000 |
| t0 | G2_fresh_replay | random | 0.669 | 0.410 | 0.907 | 10 | 1000 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G3L_per_language | - | 0.990 | 0.978 | 1.000 | 10 | 1000 |
| t0 | G3_representative | - | 0.864 | 0.690 | 0.997 | 10 | 1000 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G4_stratified_anytime | - | 0.808 | 0.609 | 0.974 | 10 | 1000 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | amplified | 0.117 | 0.030 | 0.230 | 18 | 1800 |
| population | t | G0_raw_stale | cross_rendered | 0.301 | 0.127 | 0.485 | 18 | 1800 |
| population | t | G0_raw_stale | random | 0.074 | 0.022 | 0.139 | 18 | 1800 |
| population | t | G0_raw_stale | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G0_raw_stale | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G1_stale_mcnemar | amplified | 0.204 | 0.073 | 0.361 | 18 | 1800 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.370 | 0.169 | 0.588 | 18 | 1800 |
| population | t | G1_stale_mcnemar | random | 0.172 | 0.048 | 0.321 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay | 0.556 | 0.333 | 0.778 | 18 | 1800 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.444 | 0.222 | 0.667 | 18 | 1800 |
| population | t | G2_fresh_replay | amplified | 0.179 | 0.053 | 0.336 | 18 | 1800 |
| population | t | G2_fresh_replay | cross_rendered | 0.189 | 0.052 | 0.352 | 18 | 1800 |
| population | t | G2_fresh_replay | random | 0.151 | 0.037 | 0.288 | 18 | 1800 |
| population | t | G2_fresh_replay | replay | 0.392 | 0.188 | 0.609 | 18 | 1800 |
| population | t | G2_fresh_replay | replay_fixed | 0.148 | 0.028 | 0.302 | 18 | 1800 |
| population | t | G3L_per_language | - | 0.323 | 0.120 | 0.531 | 18 | 1800 |
| population | t | G3_representative | - | 0.039 | 0.000 | 0.117 | 18 | 1800 |
| population | t | G4_stratified | - | 0.245 | 0.084 | 0.422 | 18 | 1800 |
| population | t | G4_stratified_anytime | - | 0.234 | 0.087 | 0.401 | 18 | 1800 |
| population | t | G4_stratified_fixed_alpha | - | 0.252 | 0.085 | 0.436 | 18 | 1800 |
| population | t0 | G0_raw_stale | amplified | 0.165 | 0.073 | 0.271 | 20 | 2000 |
| population | t0 | G0_raw_stale | cross_rendered | 0.256 | 0.095 | 0.445 | 20 | 2000 |
| population | t0 | G0_raw_stale | random | 0.115 | 0.051 | 0.192 | 20 | 2000 |
| population | t0 | G0_raw_stale | replay | 0.500 | 0.300 | 0.701 | 20 | 2000 |
| population | t0 | G0_raw_stale | replay_fixed | 0.500 | 0.299 | 0.700 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | amplified | 0.202 | 0.062 | 0.370 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.306 | 0.116 | 0.512 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | random | 0.169 | 0.044 | 0.332 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | replay | 0.500 | 0.300 | 0.701 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.497 | 0.294 | 0.698 | 20 | 2000 |
| population | t0 | G2_fresh_replay | amplified | 0.202 | 0.062 | 0.370 | 20 | 2000 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.306 | 0.116 | 0.512 | 20 | 2000 |
| population | t0 | G2_fresh_replay | random | 0.169 | 0.044 | 0.332 | 20 | 2000 |
| population | t0 | G2_fresh_replay | replay | 0.500 | 0.300 | 0.701 | 20 | 2000 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.497 | 0.294 | 0.698 | 20 | 2000 |
| population | t0 | G3L_per_language | - | 0.403 | 0.205 | 0.593 | 20 | 2000 |
| population | t0 | G3_representative | - | 0.071 | 0.006 | 0.165 | 20 | 2000 |
| population | t0 | G4_stratified | - | 0.459 | 0.249 | 0.659 | 20 | 2000 |
| population | t0 | G4_stratified_anytime | - | 0.340 | 0.174 | 0.514 | 20 | 2000 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.477 | 0.254 | 0.677 | 20 | 2000 |
| any_language | t | G0_raw_stale | amplified | 0.398 | 0.221 | 0.588 | 18 | 1800 |
| any_language | t | G0_raw_stale | cross_rendered | 0.707 | 0.521 | 0.872 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.419 | 0.236 | 0.612 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | amplified | 0.601 | 0.406 | 0.779 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.812 | 0.632 | 0.967 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.603 | 0.399 | 0.789 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 18 | 1800 |
| any_language | t | G2_fresh_replay | amplified | 0.602 | 0.405 | 0.786 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.593 | 0.396 | 0.778 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.591 | 0.389 | 0.778 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.834 | 0.694 | 0.965 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.313 | 0.122 | 0.512 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.064 | 0.009 | 0.154 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.482 | 0.263 | 0.698 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.158 | 0.046 | 0.297 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.271 | 0.126 | 0.434 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.144 | 0.039 | 0.278 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | amplified | 0.516 | 0.333 | 0.691 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.741 | 0.553 | 0.906 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | random | 0.455 | 0.280 | 0.627 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 19 | 1900 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | amplified | 0.675 | 0.477 | 0.855 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.796 | 0.605 | 0.948 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | random | 0.643 | 0.436 | 0.824 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 19 | 1900 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.003 | 0.000 | 0.008 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | amplified | 0.675 | 0.477 | 0.855 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.796 | 0.605 | 0.948 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | random | 0.643 | 0.436 | 0.824 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 19 | 1900 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.003 | 0.000 | 0.008 | 19 | 1900 |
| any_language | t0 | G3L_per_language | - | 0.034 | 0.012 | 0.062 | 19 | 1900 |
| any_language | t0 | G3_representative | - | 0.532 | 0.323 | 0.723 | 19 | 1900 |
| any_language | t0 | G4_stratified | - | 0.036 | 0.000 | 0.108 | 19 | 1900 |
| any_language | t0 | G4_stratified_anytime | - | 0.312 | 0.155 | 0.483 | 19 | 1900 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.022 | 0.000 | 0.066 | 19 | 1900 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | amplified | 0.081 | 0.004 | 0.173 | 9 | 900 |
| en | t | G0_raw_stale | cross_rendered | 0.473 | 0.193 | 0.750 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.058 | 0.000 | 0.132 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | amplified | 0.281 | 0.068 | 0.512 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.628 | 0.331 | 0.893 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.251 | 0.042 | 0.476 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | amplified | 0.236 | 0.043 | 0.441 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.247 | 0.017 | 0.480 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.199 | 0.037 | 0.369 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.672 | 0.426 | 0.893 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.020 | 0.004 | 0.039 | 9 | 900 |
| en | t | G3L_per_language | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| en | t | G3_representative | - | 0.003 | 0.000 | 0.010 | 9 | 900 |
| en | t | G4_stratified | - | 0.004 | 0.000 | 0.013 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.042 | 0.000 | 0.122 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.003 | 0.000 | 0.010 | 9 | 900 |
| en | t0 | G0_raw_stale | amplified | 0.165 | 0.015 | 0.355 | 8 | 800 |
| en | t0 | G0_raw_stale | cross_rendered | 0.456 | 0.119 | 0.773 | 8 | 800 |
| en | t0 | G0_raw_stale | random | 0.054 | 0.001 | 0.151 | 8 | 800 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | amplified | 0.356 | 0.092 | 0.639 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.524 | 0.171 | 0.870 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | random | 0.189 | 0.006 | 0.430 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | amplified | 0.356 | 0.092 | 0.639 | 8 | 800 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.524 | 0.171 | 0.870 | 8 | 800 |
| en | t0 | G2_fresh_replay | random | 0.189 | 0.006 | 0.430 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 8 | 800 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G3L_per_language | - | 0.006 | 0.000 | 0.016 | 8 | 800 |
| en | t0 | G3_representative | - | 0.052 | 0.000 | 0.155 | 8 | 800 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| en | t0 | G4_stratified_anytime | - | 0.135 | 0.000 | 0.340 | 8 | 800 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 8 | 800 |
| es | t | G0_raw_stale | amplified | 0.150 | 0.004 | 0.372 | 9 | 900 |
| es | t | G0_raw_stale | cross_rendered | 0.473 | 0.191 | 0.748 | 9 | 900 |
| es | t | G0_raw_stale | random | 0.149 | 0.000 | 0.371 | 9 | 900 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | amplified | 0.306 | 0.064 | 0.564 | 9 | 900 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.628 | 0.334 | 0.893 | 9 | 900 |
| es | t | G1_stale_mcnemar | random | 0.278 | 0.040 | 0.531 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G2_fresh_replay | amplified | 0.261 | 0.042 | 0.505 | 9 | 900 |
| es | t | G2_fresh_replay | cross_rendered | 0.270 | 0.017 | 0.532 | 9 | 900 |
| es | t | G2_fresh_replay | random | 0.236 | 0.036 | 0.471 | 9 | 900 |
| es | t | G2_fresh_replay | replay | 0.672 | 0.413 | 0.896 | 9 | 900 |
| es | t | G2_fresh_replay | replay_fixed | 0.122 | 0.009 | 0.328 | 9 | 900 |
| es | t | G3L_per_language | - | 0.014 | 0.000 | 0.041 | 9 | 900 |
| es | t | G3_representative | - | 0.111 | 0.000 | 0.333 | 9 | 900 |
| es | t | G4_stratified | - | 0.069 | 0.000 | 0.198 | 9 | 900 |
| es | t | G4_stratified_anytime | - | 0.138 | 0.000 | 0.331 | 9 | 900 |
| es | t | G4_stratified_fixed_alpha | - | 0.074 | 0.000 | 0.217 | 9 | 900 |
| es | t0 | G0_raw_stale | amplified | 0.312 | 0.064 | 0.576 | 10 | 1000 |
| es | t0 | G0_raw_stale | cross_rendered | 0.528 | 0.233 | 0.804 | 10 | 1000 |
| es | t0 | G0_raw_stale | random | 0.263 | 0.053 | 0.513 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | amplified | 0.419 | 0.130 | 0.699 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.614 | 0.319 | 0.893 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | random | 0.433 | 0.155 | 0.713 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | amplified | 0.419 | 0.130 | 0.699 | 10 | 1000 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.614 | 0.319 | 0.893 | 10 | 1000 |
| es | t0 | G2_fresh_replay | random | 0.433 | 0.155 | 0.713 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| es | t0 | G3L_per_language | - | 0.025 | 0.002 | 0.061 | 10 | 1000 |
| es | t0 | G3_representative | - | 0.295 | 0.055 | 0.576 | 10 | 1000 |
| es | t0 | G4_stratified | - | 0.002 | 0.000 | 0.006 | 10 | 1000 |
| es | t0 | G4_stratified_anytime | - | 0.250 | 0.069 | 0.460 | 10 | 1000 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G0_raw_stale | amplified | 0.240 | 0.038 | 0.482 | 10 | 1000 |
| zh | t | G0_raw_stale | cross_rendered | 0.514 | 0.258 | 0.761 | 10 | 1000 |
| zh | t | G0_raw_stale | random | 0.206 | 0.021 | 0.461 | 10 | 1000 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | amplified | 0.387 | 0.128 | 0.646 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.664 | 0.380 | 0.903 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | random | 0.340 | 0.104 | 0.592 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t | G2_fresh_replay | amplified | 0.383 | 0.116 | 0.652 | 10 | 1000 |
| zh | t | G2_fresh_replay | cross_rendered | 0.367 | 0.099 | 0.634 | 10 | 1000 |
| zh | t | G2_fresh_replay | random | 0.340 | 0.109 | 0.600 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay | 0.718 | 0.482 | 0.948 | 10 | 1000 |
| zh | t | G2_fresh_replay | replay_fixed | 0.188 | 0.008 | 0.449 | 10 | 1000 |
| zh | t | G3L_per_language | - | 0.012 | 0.001 | 0.031 | 10 | 1000 |
| zh | t | G3_representative | - | 0.268 | 0.066 | 0.536 | 10 | 1000 |
| zh | t | G4_stratified | - | 0.050 | 0.001 | 0.118 | 10 | 1000 |
| zh | t | G4_stratified_anytime | - | 0.161 | 0.041 | 0.328 | 10 | 1000 |
| zh | t | G4_stratified_fixed_alpha | - | 0.046 | 0.001 | 0.115 | 10 | 1000 |
| zh | t0 | G0_raw_stale | amplified | 0.296 | 0.083 | 0.513 | 10 | 1000 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.516 | 0.229 | 0.785 | 10 | 1000 |
| zh | t0 | G0_raw_stale | random | 0.171 | 0.041 | 0.313 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | amplified | 0.471 | 0.190 | 0.749 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.614 | 0.320 | 0.896 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | random | 0.379 | 0.103 | 0.667 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | amplified | 0.471 | 0.190 | 0.749 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.614 | 0.320 | 0.896 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | random | 0.379 | 0.103 | 0.667 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G3L_per_language | - | 0.022 | 0.004 | 0.049 | 10 | 1000 |
| zh | t0 | G3_representative | - | 0.216 | 0.041 | 0.419 | 10 | 1000 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| zh | t0 | G4_stratified_anytime | - | 0.255 | 0.067 | 0.486 | 10 | 1000 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G0_raw_stale | amplified | 0.277 | 0.068 | 0.527 | 9 | 900 |
| hi | t | G0_raw_stale | cross_rendered | 0.629 | 0.382 | 0.867 | 9 | 900 |
| hi | t | G0_raw_stale | random | 0.301 | 0.071 | 0.576 | 9 | 900 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G1_stale_mcnemar | amplified | 0.501 | 0.240 | 0.764 | 9 | 900 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.768 | 0.444 | 0.992 | 9 | 900 |
| hi | t | G1_stale_mcnemar | random | 0.479 | 0.201 | 0.764 | 9 | 900 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G2_fresh_replay | amplified | 0.519 | 0.233 | 0.801 | 9 | 900 |
| hi | t | G2_fresh_replay | cross_rendered | 0.504 | 0.209 | 0.799 | 9 | 900 |
| hi | t | G2_fresh_replay | random | 0.486 | 0.190 | 0.782 | 9 | 900 |
| hi | t | G2_fresh_replay | replay | 0.782 | 0.556 | 0.948 | 9 | 900 |
| hi | t | G2_fresh_replay | replay_fixed | 0.112 | 0.008 | 0.302 | 9 | 900 |
| hi | t | G3L_per_language | - | 0.011 | 0.000 | 0.031 | 9 | 900 |
| hi | t | G3_representative | - | 0.409 | 0.111 | 0.742 | 9 | 900 |
| hi | t | G4_stratified | - | 0.038 | 0.000 | 0.111 | 9 | 900 |
| hi | t | G4_stratified_anytime | - | 0.132 | 0.000 | 0.313 | 9 | 900 |
| hi | t | G4_stratified_fixed_alpha | - | 0.039 | 0.000 | 0.114 | 9 | 900 |
| hi | t0 | G0_raw_stale | amplified | 0.401 | 0.183 | 0.633 | 11 | 1100 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.734 | 0.488 | 0.935 | 11 | 1100 |
| hi | t0 | G0_raw_stale | random | 0.311 | 0.135 | 0.498 | 11 | 1100 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | amplified | 0.622 | 0.367 | 0.862 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.811 | 0.545 | 0.995 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | random | 0.565 | 0.303 | 0.825 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | amplified | 0.622 | 0.367 | 0.862 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.811 | 0.545 | 0.995 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | random | 0.565 | 0.303 | 0.825 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G3L_per_language | - | 0.019 | 0.002 | 0.045 | 11 | 1100 |
| hi | t0 | G3_representative | - | 0.429 | 0.177 | 0.688 | 11 | 1100 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G4_stratified_anytime | - | 0.226 | 0.061 | 0.434 | 11 | 1100 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G0_raw_stale | amplified | 0.389 | 0.180 | 0.606 | 13 | 1300 |
| sw | t | G0_raw_stale | cross_rendered | 0.702 | 0.477 | 0.909 | 13 | 1300 |
| sw | t | G0_raw_stale | random | 0.441 | 0.232 | 0.656 | 13 | 1300 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 13 | 1300 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 13 | 1300 |
| sw | t | G1_stale_mcnemar | amplified | 0.597 | 0.368 | 0.817 | 13 | 1300 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.775 | 0.546 | 0.996 | 13 | 1300 |
| sw | t | G1_stale_mcnemar | random | 0.668 | 0.444 | 0.864 | 13 | 1300 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 13 | 1300 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 13 | 1300 |
| sw | t | G2_fresh_replay | amplified | 0.612 | 0.371 | 0.844 | 13 | 1300 |
| sw | t | G2_fresh_replay | cross_rendered | 0.614 | 0.378 | 0.844 | 13 | 1300 |
| sw | t | G2_fresh_replay | random | 0.659 | 0.429 | 0.868 | 13 | 1300 |
| sw | t | G2_fresh_replay | replay | 0.836 | 0.669 | 0.985 | 13 | 1300 |
| sw | t | G2_fresh_replay | replay_fixed | 0.292 | 0.084 | 0.530 | 13 | 1300 |
| sw | t | G3L_per_language | - | 0.081 | 0.002 | 0.205 | 13 | 1300 |
| sw | t | G3_representative | - | 0.513 | 0.261 | 0.765 | 13 | 1300 |
| sw | t | G4_stratified | - | 0.182 | 0.026 | 0.371 | 13 | 1300 |
| sw | t | G4_stratified_anytime | - | 0.288 | 0.100 | 0.494 | 13 | 1300 |
| sw | t | G4_stratified_fixed_alpha | - | 0.165 | 0.012 | 0.346 | 13 | 1300 |
| sw | t0 | G0_raw_stale | amplified | 0.547 | 0.307 | 0.771 | 12 | 1200 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.703 | 0.452 | 0.917 | 12 | 1200 |
| sw | t0 | G0_raw_stale | random | 0.556 | 0.328 | 0.784 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | amplified | 0.666 | 0.413 | 0.908 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.758 | 0.513 | 0.985 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | random | 0.728 | 0.482 | 0.948 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.004 | 0.000 | 0.013 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | amplified | 0.666 | 0.413 | 0.908 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.758 | 0.513 | 0.985 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | random | 0.728 | 0.482 | 0.948 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.004 | 0.000 | 0.013 | 12 | 1200 |
| sw | t0 | G3L_per_language | - | 0.037 | 0.003 | 0.077 | 12 | 1200 |
| sw | t0 | G3_representative | - | 0.627 | 0.372 | 0.865 | 12 | 1200 |
| sw | t0 | G4_stratified | - | 0.058 | 0.000 | 0.169 | 12 | 1200 |
| sw | t0 | G4_stratified_anytime | - | 0.301 | 0.094 | 0.522 | 12 | 1200 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.035 | 0.000 | 0.105 | 12 | 1200 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.120 | 0.591 | 0.204 | 0.745 | False | 0.585 | 0.204 |
| t | qwen3-8b | qwen3-8b-q8 | 0.125 | 0.621 | 0.226 | 0.794 | False | 0.621 | 0.219 |
| t | qwen3-8b | qwen3-8b-q4 | 0.069 | 0.513 | 0.203 | 0.597 | False | 0.514 | 0.196 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.099 | 0.650 | 0.191 | 0.761 | False | 0.646 | 0.188 |
| t | qwen3-8b | qwen3-8b-k2 | 0.268 | 0.874 | 0.113 | 0.948 | False | 0.877 | 0.109 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.187 | 0.765 | 0.189 | 0.840 | False | 0.766 | 0.198 |
| t | qwen3-8b | llama31-8b-bf16 | 0.197 | 0.541 | 0.293 | 0.722 | False | 0.538 | 0.285 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.090 | 0.479 | 0.165 | 0.690 | False | 0.476 | 0.160 |
| t | qwen3-8b | qwen3-8b-bf16-fix | 0.051 | 0.500 | 0.145 | 0.595 | False | 0.496 | 0.144 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.187 | 0.765 | 0.130 | 0.840 | False | 0.765 | 0.132 |
| t | gemma3-12b | gemma3-12b-q8 | 0.186 | 0.723 | 0.135 | 0.831 | False | 0.718 | 0.133 |
| t | gemma3-12b | gemma3-12b-q4 | 0.186 | 0.713 | 0.132 | 0.830 | False | 0.710 | 0.132 |
| t | gemma3-12b | gemma3-12b-qat | 0.176 | 0.743 | 0.154 | 0.802 | False | 0.741 | 0.158 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.349 | 0.839 | 0.305 | 0.928 | False | 0.835 | 0.307 |
| t | gemma3-12b | gemma3-12b-k2 | 0.273 | 0.880 | 0.101 | 0.940 | False | 0.885 | 0.100 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.120 | 0.591 | 0.112 | 0.745 | False | 0.588 | 0.112 |
| t | gemma3-12b | llama31-8b-bf16 | 0.197 | 0.541 | 0.250 | 0.722 | False | 0.538 | 0.248 |
| t | llama31-8b | llama31-8b-bf16 | 0.197 | 0.541 | 0.212 | 0.722 | False | 0.543 | 0.211 |
| t | llama31-8b | llama31-8b-q8 | 0.198 | 0.539 | 0.233 | 0.676 | False | 0.536 | 0.232 |
| t | llama31-8b | llama31-8b-q4 | 0.194 | 0.537 | 0.227 | 0.705 | False | 0.533 | 0.227 |
| t | llama31-8b | llama32-3b-bf16 | 0.367 | 0.739 | 0.519 | 0.832 | False | 0.735 | 0.515 |
| t | llama31-8b | llama31-8b-k2 | 0.236 | 0.715 | 0.184 | 0.855 | False | 0.710 | 0.189 |
| t | llama31-8b | qwen3-8b-bf16 | 0.120 | 0.591 | 0.090 | 0.745 | False | 0.586 | 0.089 |
| t | llama31-8b | gemma3-12b-bf16 | 0.187 | 0.765 | 0.101 | 0.840 | False | 0.764 | 0.100 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.090 | 0.479 | 0.181 | 0.690 | False | 0.477 | 0.180 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.133 | 0.564 | 0.259 | 0.728 | False | 0.563 | 0.260 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.120 | 0.591 | 0.182 | 0.745 | False | 0.593 | 0.180 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.060 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.098 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.273 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.187 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.105 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-bf16-fix | 0.056 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.174 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.177 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.165 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.355 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.263 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.187 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.187 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.178 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.197 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.330 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.232 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.170 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.105 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.123 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.099 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.206 | 0.180 | 0.236 | 800 | 0.037 | 0.032 | 0.043 | 4767 | 0.414 | 611.168 |
| t | G2_fresh_replay | replay_fixed | 0.196 | 0.170 | 0.225 | 800 | 0.037 | 0.032 | 0.042 | 4767 | 0.912 | 547.674 |
| t | G3L_per_language | - | 0.575 | 0.540 | 0.609 | 800 | 0.141 | 0.132 | 0.152 | 4767 | 0.997 | 4000.000 |
| t | G3_representative | - | 0.236 | 0.208 | 0.267 | 800 | 0.044 | 0.038 | 0.050 | 4767 | 0.869 | 4000.000 |
| t | G4_stratified | - | 0.005 | 0.002 | 0.013 | 800 | 0.001 | 0.000 | 0.002 | 4767 | 0.899 | 4285.759 |
| t | G4_stratified_anytime | - | 0.004 | 0.001 | 0.011 | 800 | 0.001 | 0.000 | 0.002 | 4767 | 0.779 | 3428.588 |
| t | G4_stratified_fixed_alpha | - | 0.130 | 0.108 | 0.155 | 800 | 0.024 | 0.020 | 0.028 | 4767 | 0.988 | 4225.790 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 0.079 | 478.401 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 0.982 | 340.812 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 0.995 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 0.892 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 0.991 | 4198.871 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 0.713 | 3388.001 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4709 | 1.000 | 4156.354 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.086 | 0.125 | 0.455 | 1.000 | 19 |
| t | replay | 100 | 100.000 | 0.062 | 0.117 | 0.421 | 0.997 | 19 |
| t | replay | 200 | 170.659 | 0.046 | 0.110 | 0.380 | 0.997 | 19 |
| t | replay | 400 | 193.796 | 0.044 | 0.110 | 0.384 | 0.997 | 19 |
| t | replay | 800 | 248.790 | 0.039 | 0.112 | 0.390 | 0.994 | 19 |
| t | replay | 1600 | 330.118 | 0.032 | 0.108 | 0.391 | 1.000 | 19 |
| t | replay_fixed | 50 | 50.000 | 0.077 | 0.137 | 0.206 | 1.000 | 19 |
| t | replay_fixed | 100 | 93.224 | 0.058 | 0.131 | 0.155 |  | 19 |
| t | replay_fixed | 200 | 150.007 | 0.051 | 0.129 | 0.150 |  | 19 |
| t | replay_fixed | 400 | 195.690 | 0.047 | 0.128 | 0.158 |  | 19 |
| t | replay_fixed | 800 | 253.678 | 0.042 | 0.132 | 0.200 |  | 19 |
| t | replay_fixed | 1600 | 335.883 | 0.038 | 0.137 | 0.252 |  | 19 |
| t0 | replay | 50 | 50.000 | 0.059 | 0.423 | 0.500 | 1.000 | 19 |
| t0 | replay | 100 | 99.718 | 0.036 | 0.424 | 0.500 | 1.000 | 19 |
| t0 | replay | 200 | 144.127 | 0.027 | 0.423 | 0.500 | 1.000 | 19 |
| t0 | replay | 400 | 155.043 | 0.024 | 0.422 | 0.500 | 1.000 | 19 |
| t0 | replay | 800 | 202.839 | 0.020 | 0.416 | 0.500 | 1.000 | 19 |
| t0 | replay | 1600 | 262.234 | 0.014 | 0.407 | 0.500 | 1.000 | 19 |
| t0 | replay_fixed | 50 | 50.000 | 0.060 | 0.339 | 0.432 |  | 19 |
| t0 | replay_fixed | 100 | 90.281 | 0.047 | 0.339 | 0.495 |  | 19 |
| t0 | replay_fixed | 200 | 146.750 | 0.040 | 0.339 | 0.493 |  | 19 |
| t0 | replay_fixed | 400 | 173.451 | 0.037 | 0.338 | 0.500 |  | 19 |
| t0 | replay_fixed | 800 | 227.733 | 0.032 | 0.337 | 0.500 |  | 19 |
| t0 | replay_fixed | 1600 | 290.880 | 0.027 | 0.341 | 0.500 |  | 19 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 0.685 | 0.400 | 0.967 | 9 | 540 | 0.261 |
| t | 0.500 | G2_fresh_replay | hi | 0.667 | 0.338 | 0.898 | 8 | 540 | 0.261 |
| t | 0.500 | G2_fresh_replay | sw | 0.745 | 0.497 | 0.964 | 11 | 780 | 0.261 |
| t | 0.500 | G2_fresh_replay | zh | 0.696 | 0.404 | 0.985 | 9 | 600 | 0.261 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.044 | 0.000 | 0.119 | 9 | 540 | 0.261 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.019 | 0.000 | 0.056 | 8 | 540 | 0.261 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.138 | 0.012 | 0.330 | 11 | 780 | 0.261 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.026 | 0.000 | 0.059 | 9 | 600 | 0.261 |
| t | 0.700 | G2_fresh_replay | es | 0.726 | 0.487 | 0.956 | 9 | 540 | 0.332 |
| t | 0.700 | G2_fresh_replay | hi | 0.719 | 0.431 | 0.931 | 8 | 540 | 0.332 |
| t | 0.700 | G2_fresh_replay | sw | 0.782 | 0.556 | 0.968 | 11 | 780 | 0.332 |
| t | 0.700 | G2_fresh_replay | zh | 0.737 | 0.496 | 0.974 | 9 | 600 | 0.332 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.050 | 0.000 | 0.131 | 9 | 540 | 0.332 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.033 | 0.000 | 0.100 | 8 | 540 | 0.332 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.139 | 0.013 | 0.327 | 11 | 780 | 0.332 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.035 | 0.000 | 0.094 | 9 | 600 | 0.332 |
| t | 0.900 | G2_fresh_replay | es | 0.681 | 0.433 | 0.907 | 9 | 540 | 0.551 |
| t | 0.900 | G2_fresh_replay | hi | 0.773 | 0.517 | 0.952 | 8 | 540 | 0.551 |
| t | 0.900 | G2_fresh_replay | sw | 0.814 | 0.614 | 0.961 | 11 | 780 | 0.551 |
| t | 0.900 | G2_fresh_replay | zh | 0.704 | 0.439 | 0.915 | 9 | 600 | 0.551 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.072 | 0.000 | 0.213 | 9 | 540 | 0.551 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.049 | 0.000 | 0.145 | 8 | 540 | 0.551 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.163 | 0.006 | 0.379 | 11 | 780 | 0.551 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.068 | 0.000 | 0.154 | 9 | 600 | 0.551 |
| t | 0.970 | G2_fresh_replay | es | 0.639 | 0.365 | 0.885 | 9 | 540 | 0.789 |
| t | 0.970 | G2_fresh_replay | hi | 0.750 | 0.498 | 0.940 | 8 | 540 | 0.789 |
| t | 0.970 | G2_fresh_replay | sw | 0.793 | 0.590 | 0.952 | 11 | 780 | 0.789 |
| t | 0.970 | G2_fresh_replay | zh | 0.667 | 0.389 | 0.893 | 9 | 600 | 0.789 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.072 | 0.000 | 0.209 | 9 | 540 | 0.789 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.046 | 0.000 | 0.125 | 8 | 540 | 0.789 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.174 | 0.021 | 0.380 | 11 | 780 | 0.789 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.056 | 0.000 | 0.126 | 9 | 600 | 0.789 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.225 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.225 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.225 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.225 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.225 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.225 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 10 | 720 | 0.225 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.225 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.281 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.281 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.281 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.281 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.281 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.281 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.003 | 0.000 | 0.010 | 10 | 720 | 0.281 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.281 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.477 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.477 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.477 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.477 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.477 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 10 | 660 | 0.477 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.052 | 0.000 | 0.155 | 10 | 720 | 0.477 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 9 | 600 | 0.477 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.735 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 10 | 660 | 0.735 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 10 | 720 | 0.735 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 9 | 600 | 0.735 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.054 | 0.000 | 0.161 | 9 | 600 | 0.735 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.022 | 0.000 | 0.065 | 10 | 660 | 0.735 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.120 | 0.000 | 0.288 | 10 | 720 | 0.735 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.024 | 0.000 | 0.072 | 9 | 600 | 0.735 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.022 | 0.000 | 0.044 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | es | 0.128 | 0.006 | 0.350 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | hi | 0.434 | 0.131 | 0.756 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | sw | 0.517 | 0.244 | 0.776 | 11 | 520 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | zh | 0.267 | 0.017 | 0.531 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.075 | 0.043 | 0.127 | 160 |
| t | G3_representative | 2000 |  | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.075 | 0.043 | 0.127 | 160 |
| t | G3_representative | 2000 |  | hi | 0.423 | 0.125 | 0.750 | 8 | 360 | 0.075 | 0.043 | 0.127 | 160 |
| t | G3_representative | 2000 |  | sw | 0.493 | 0.214 | 0.757 | 11 | 520 | 0.075 | 0.043 | 0.127 | 160 |
| t | G3_representative | 2000 |  | zh | 0.260 | 0.000 | 0.528 | 9 | 400 | 0.075 | 0.043 | 0.127 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | hi | 0.416 | 0.125 | 0.750 | 8 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | sw | 0.481 | 0.208 | 0.749 | 11 | 520 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 4000 |  | zh | 0.256 | 0.000 | 0.542 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | es | 0.111 | 0.000 | 0.333 | 9 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | hi | 0.392 | 0.125 | 0.750 | 8 | 360 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | sw | 0.447 | 0.176 | 0.718 | 11 | 520 | 0.031 | 0.013 | 0.071 | 160 |
| t | G3_representative | 8000 |  | zh | 0.238 | 0.000 | 0.490 | 9 | 400 | 0.031 | 0.013 | 0.071 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.019 | 0.000 | 0.053 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.125 | 0.003 | 0.336 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.150 | 0.006 | 0.400 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.261 | 0.057 | 0.505 | 11 | 520 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.211 | 0.000 | 0.444 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.031 | 0.000 | 0.086 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.128 | 0.003 | 0.322 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.094 | 0.000 | 0.275 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.233 | 0.040 | 0.472 | 11 | 520 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.156 | 0.000 | 0.322 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.033 | 0.000 | 0.094 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.119 | 0.003 | 0.292 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.098 | 0.002 | 0.286 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.222 | 0.038 | 0.447 | 11 | 520 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.138 | 0.003 | 0.306 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.108 | 0.000 | 0.319 | 9 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.119 | 0.000 | 0.356 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.222 | 0.005 | 0.481 | 11 | 520 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.164 | 0.000 | 0.375 | 9 | 400 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.003 | 0.000 | 0.008 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.067 | 0.000 | 0.194 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.056 | 0.000 | 0.169 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.164 | 0.005 | 0.375 | 11 | 520 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.067 | 0.000 | 0.167 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.011 | 0.000 | 0.033 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.064 | 0.000 | 0.169 | 9 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.059 | 0.000 | 0.178 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.155 | 0.014 | 0.361 | 11 | 520 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.053 | 0.000 | 0.158 | 9 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.067 | 0.000 | 0.200 | 9 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.066 | 0.000 | 0.197 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.170 | 0.000 | 0.382 | 11 | 520 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.078 | 0.000 | 0.194 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.025 | 0.000 | 0.075 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.016 | 0.000 | 0.047 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.117 | 0.000 | 0.307 | 11 | 520 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.014 | 0.000 | 0.042 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.014 | 0.000 | 0.042 | 9 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.006 | 0.000 | 0.019 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.092 | 0.000 | 0.255 | 11 | 520 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.031 | 0.000 | 0.092 | 9 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.028 | 0.000 | 0.084 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.126 | 0.000 | 0.316 | 11 | 520 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.028 | 0.000 | 0.078 | 9 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.080 | 0.000 | 0.239 | 11 | 520 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.066 | 0.000 | 0.198 | 11 | 520 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.019 | 0.006 | 0.054 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.048 | 0.000 | 0.145 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.294 | 0.083 | 0.544 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.455 | 0.200 | 0.713 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.599 | 0.334 | 0.853 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.268 | 0.044 | 0.490 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.037 | 0.000 | 0.113 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.264 | 0.056 | 0.511 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.415 | 0.165 | 0.672 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.565 | 0.297 | 0.843 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.212 | 0.029 | 0.414 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.016 | 0.000 | 0.048 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.217 | 0.050 | 0.444 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.355 | 0.118 | 0.607 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.512 | 0.223 | 0.795 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.138 | 0.000 | 0.300 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.004 | 0.000 | 0.011 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.200 | 0.033 | 0.444 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.318 | 0.095 | 0.570 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.497 | 0.203 | 0.792 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.086 | 0.000 | 0.189 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.095 | 0.000 | 0.275 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.100 | 0.000 | 0.290 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.077 | 0.000 | 0.233 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.006 | 0.000 | 0.017 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.087 | 0.000 | 0.253 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.072 | 0.000 | 0.217 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.040 | 0.000 | 0.120 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.003 | 0.000 | 0.008 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.058 | 0.000 | 0.168 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.013 | 0.000 | 0.037 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.013 | 0.000 | 0.037 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.020 | 0.000 | 0.060 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.003 | 0.000 | 0.008 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 7 | 320 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 10 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 9 | 400 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.372 | 0.337 | 0.193 | 0.171 | 0.293 |
| es | 0.202 | 0.209 | 0.122 | 0.088 | 0.175 |
| hi | 0.470 | 0.481 | 0.604 | 0.287 | 0.440 |
| sw | 0.211 | 0.213 | 0.126 | 0.158 | 0.170 |
| zh | 0.411 | 0.419 | 0.317 | 0.160 | 0.448 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.354 | 0.617 | 0.607 | 0.578 | 0.870 |
| es | 0.461 | 0.180 | 0.317 | 0.292 | 0.728 |
| hi | 0.765 | 0.617 | 0.598 | 0.596 | 0.872 |
| sw | 0.819 | 0.607 | 0.811 | 0.149 | 0.807 |
| zh | 0.415 | 0.269 | 0.330 | 0.267 | 0.422 |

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
| en | 0.000 | 0.500 | 0.545 | 0.417 | 0.400 |
| es | 0.500 | 0.000 | 0.455 | 0.167 | 0.300 |
| hi | 0.750 | 0.600 | 0.000 | 0.667 | 0.700 |
| sw | 0.750 | 0.500 | 0.909 | 0.000 | 0.400 |
| zh | 0.375 | 0.200 | 0.182 | 0.083 | 0.000 |

## Mechanism transfer: t_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.717 | 0.983 | 0.828 |
| model_swap | 1.000 | 0.775 |  | 0.850 |
| prompt |  | 0.942 |  | 1.000 |
| quantization | 0.744 | 0.711 |  | 0.861 |
| retriever | 1.000 | 0.911 |  |  |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.939 | 0.983 | 0.900 |
| model_swap | 1.000 | 0.975 |  | 0.994 |
| prompt |  | 0.908 |  | 1.000 |
| quantization | 0.900 | 0.728 |  | 0.856 |
| retriever | 1.000 | 0.928 |  |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.667 | 0.650 | 0.806 |
| model_swap | 1.000 | 0.533 |  | 0.800 |
| prompt |  | 0.942 |  | 1.000 |
| quantization | 0.761 | 0.628 |  | 0.817 |
| retriever | 1.000 | 0.661 |  |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.978 | 0.983 | 0.956 |
| model_swap | 1.000 | 0.883 |  | 0.961 |
| prompt |  | 0.717 |  | 0.983 |
| quantization | 0.689 | 0.317 |  | 0.594 |
| retriever | 1.000 | 1.000 |  |  |

## Mechanism transfer: t0_amplified

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.611 | 0.525 | 0.922 |
| model_swap | 1.000 | 0.650 | 0.000 | 0.928 |
| prompt |  | 0.925 |  | 1.000 |
| quantization | 1.000 | 0.244 | 0.067 | 0.644 |
| retriever | 1.000 | 0.867 | 0.050 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.989 | 0.642 | 1.000 |
| model_swap | 1.000 | 1.000 | 0.017 | 1.000 |
| prompt |  | 0.983 |  | 1.000 |
| quantization | 1.000 | 0.778 | 0.167 | 0.856 |
| retriever | 1.000 | 0.994 | 0.467 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.667 | 0.183 | 0.894 |
| model_swap | 1.000 | 0.508 | 0.083 | 0.794 |
| prompt |  | 0.983 |  | 1.000 |
| quantization | 1.000 | 0.661 | 0.083 | 0.839 |
| retriever | 1.000 | 0.667 | 0.067 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| prompt |  | 1.000 |  | 1.000 |
| quantization | 1.000 | 0.933 | 1.000 | 0.950 |
| retriever | 1.000 | 1.000 | 1.000 |  |
