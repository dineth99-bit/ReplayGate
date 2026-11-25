# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.002 | -0.004 | 0.009 | 0.000 | 0.014 | -0.007 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.026 | -0.024 | -0.080 | 0.004 | 0.010 | -0.014 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.007 | 0.013 | -0.046 | 0.002 | -0.019 | 0.043 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.079 | 0.083 | 0.073 | 0.079 | 0.051 | -0.017 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | -0.107 | -0.100 | -0.146 | -0.037 | -0.176 | -0.328 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.049 | 0.051 | 0.001 | 0.106 | 0.043 | -0.024 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.075 | -0.062 | -0.171 | -0.043 | -0.159 | -0.107 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.003 | -0.003 | -0.001 | -0.001 | -0.003 | 0.003 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.034 | 0.038 | 0.020 | 0.016 | 0.031 | 0.007 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.039 | 0.044 | 0.026 | 0.017 | 0.016 | -0.024 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.143 | 0.140 | 0.177 | 0.137 | 0.127 | 0.180 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.118 | 0.123 | 0.087 | 0.100 | 0.091 | 0.123 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | 0.107 | 0.100 | 0.146 | 0.037 | 0.176 | 0.328 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.156 | 0.151 | 0.147 | 0.142 | 0.219 | 0.303 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.001 | -0.001 | 0.002 | -0.006 | -0.010 | 0.031 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.016 | 0.019 | -0.006 | 0.003 | 0.020 | 0.030 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.080 | 0.070 | 0.148 | 0.077 | 0.127 | 0.144 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.077 | 0.080 | 0.080 | 0.069 | 0.043 | 0.051 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.049 | -0.051 | -0.001 | -0.106 | -0.043 | 0.024 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.156 | -0.151 | -0.147 | -0.142 | -0.219 | -0.303 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | -0.012 | -0.016 | 0.007 | 0.014 | -0.013 | -0.027 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.075 | 0.062 | 0.171 | 0.043 | 0.159 | 0.107 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.008 | 0.007 | 0.013 | 0.000 | 0.020 | 0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.021 | -0.020 | -0.087 | 0.000 | 0.053 | 0.013 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.019 | 0.027 | -0.053 | 0.000 | 0.013 | 0.073 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.093 | 0.100 | 0.073 | 0.080 | 0.047 | 0.013 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | -0.090 | -0.080 | -0.153 | -0.033 | -0.153 | -0.293 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.077 | 0.087 | 0.000 | 0.100 | 0.027 | 0.027 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.056 | -0.040 | -0.167 | -0.040 | -0.147 | -0.100 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.002 | 0.000 | -0.007 | -0.007 | -0.020 | -0.007 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.020 | 0.020 | 0.027 | 0.007 | 0.040 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.033 | 0.040 | 0.013 | 0.007 | 0.013 | -0.033 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.138 | 0.133 | 0.173 | 0.140 | 0.133 | 0.173 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | 0.120 | 0.127 | 0.093 | 0.093 | 0.080 | 0.120 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | 0.090 | 0.080 | 0.153 | 0.033 | 0.153 | 0.293 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | 0.167 | 0.167 | 0.153 | 0.133 | 0.180 | 0.320 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.016 | -0.020 | 0.000 | 0.000 | 0.007 | 0.007 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | -0.021 | -0.027 | -0.013 | 0.013 | 0.020 | -0.013 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.050 | 0.040 | 0.107 | 0.047 | 0.100 | 0.113 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.057 | 0.053 | 0.067 | 0.073 | 0.093 | 0.060 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.077 | -0.087 | 0.000 | -0.100 | -0.027 | -0.027 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | -0.167 | -0.167 | -0.153 | -0.133 | -0.180 | -0.320 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | -0.022 | -0.027 | -0.007 | 0.007 | -0.013 | 0.013 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.056 | 0.040 | 0.167 | 0.040 | 0.147 | 0.100 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | cross_rendered | 0.045 | 0.037 | 0.056 | 2000 |
| t | G0_raw_stale | random | 0.330 | 0.310 | 0.351 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 0.978 | 0.970 | 0.983 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.002 | 0.001 | 0.004 | 2000 |
| t | G1_stale_mcnemar | random | 0.045 | 0.037 | 0.055 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.665 | 0.644 | 0.685 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.023 | 0.017 | 0.031 | 2000 |
| t | G2_fresh_replay | random | 0.018 | 0.013 | 0.024 | 2000 |
| t | G2_fresh_replay | replay | 0.015 | 0.011 | 0.021 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.009 | 0.005 | 0.014 | 2000 |
| t | G3L_per_language | - | 0.083 | 0.072 | 0.096 | 2000 |
| t | G3_representative | - | 0.035 | 0.028 | 0.045 | 2000 |
| t | G4_stratified | - | 0.009 | 0.006 | 0.015 | 2000 |
| t | G4_stratified_anytime | - | 0.003 | 0.001 | 0.007 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.019 | 0.014 | 0.026 | 2000 |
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
| t | G0_raw_stale | cross_rendered | 0.682 | 0.463 | 0.872 | 12 | 1200 |
| t | G0_raw_stale | random | 0.963 | 0.891 | 1.000 | 12 | 1200 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G1_stale_mcnemar | cross_rendered | 0.268 | 0.095 | 0.460 | 12 | 1200 |
| t | G1_stale_mcnemar | random | 0.863 | 0.709 | 0.978 | 12 | 1200 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G2_fresh_replay | cross_rendered | 0.392 | 0.185 | 0.604 | 12 | 1200 |
| t | G2_fresh_replay | random | 0.776 | 0.593 | 0.937 | 12 | 1200 |
| t | G2_fresh_replay | replay | 0.003 | 0.000 | 0.008 | 12 | 1200 |
| t | G2_fresh_replay | replay_fixed | 0.876 | 0.707 | 0.987 | 12 | 1200 |
| t | G3L_per_language | - | 0.964 | 0.893 | 1.000 | 12 | 1200 |
| t | G3_representative | - | 0.924 | 0.772 | 1.000 | 12 | 1200 |
| t | G4_stratified | - | 0.931 | 0.792 | 1.000 | 12 | 1200 |
| t | G4_stratified_anytime | - | 0.916 | 0.754 | 0.999 | 12 | 1200 |
| t | G4_stratified_fixed_alpha | - | 0.934 | 0.802 | 1.000 | 12 | 1200 |
| t0 | G0_raw_stale | cross_rendered | 0.732 | 0.527 | 0.910 | 12 | 1200 |
| t0 | G0_raw_stale | random | 0.951 | 0.865 | 1.000 | 12 | 1200 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.262 | 0.084 | 0.464 | 12 | 1200 |
| t0 | G1_stale_mcnemar | random | 0.792 | 0.592 | 0.967 | 12 | 1200 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t0 | G2_fresh_replay | cross_rendered | 0.262 | 0.084 | 0.464 | 12 | 1200 |
| t0 | G2_fresh_replay | random | 0.792 | 0.592 | 0.967 | 12 | 1200 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t0 | G3L_per_language | - | 0.993 | 0.981 | 1.000 | 12 | 1200 |
| t0 | G3_representative | - | 0.962 | 0.888 | 1.000 | 12 | 1200 |
| t0 | G4_stratified | - | 0.997 | 0.993 | 1.000 | 12 | 1200 |
| t0 | G4_stratified_anytime | - | 0.887 | 0.730 | 1.000 | 12 | 1200 |
| t0 | G4_stratified_fixed_alpha | - | 0.997 | 0.993 | 1.000 | 12 | 1200 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | cross_rendered | 0.182 | 0.062 | 0.326 | 21 | 2100 |
| population | t | G0_raw_stale | random | 0.073 | 0.011 | 0.147 | 21 | 2100 |
| population | t | G0_raw_stale | replay | 0.571 | 0.381 | 0.762 | 21 | 2100 |
| population | t | G0_raw_stale | replay_fixed | 0.429 | 0.238 | 0.619 | 21 | 2100 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.419 | 0.245 | 0.614 | 21 | 2100 |
| population | t | G1_stale_mcnemar | random | 0.083 | 0.015 | 0.184 | 21 | 2100 |
| population | t | G1_stale_mcnemar | replay | 0.571 | 0.381 | 0.762 | 21 | 2100 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.393 | 0.190 | 0.585 | 21 | 2100 |
| population | t | G2_fresh_replay | cross_rendered | 0.349 | 0.183 | 0.530 | 21 | 2100 |
| population | t | G2_fresh_replay | random | 0.130 | 0.036 | 0.249 | 21 | 2100 |
| population | t | G2_fresh_replay | replay | 0.573 | 0.381 | 0.766 | 21 | 2100 |
| population | t | G2_fresh_replay | replay_fixed | 0.181 | 0.065 | 0.320 | 21 | 2100 |
| population | t | G3L_per_language | - | 0.108 | 0.030 | 0.206 | 21 | 2100 |
| population | t | G3_representative | - | 0.050 | 0.000 | 0.144 | 21 | 2100 |
| population | t | G4_stratified | - | 0.088 | 0.022 | 0.178 | 21 | 2100 |
| population | t | G4_stratified_anytime | - | 0.052 | 0.003 | 0.147 | 21 | 2100 |
| population | t | G4_stratified_fixed_alpha | - | 0.099 | 0.029 | 0.190 | 21 | 2100 |
| population | t0 | G0_raw_stale | cross_rendered | 0.153 | 0.041 | 0.282 | 21 | 2100 |
| population | t0 | G0_raw_stale | random | 0.030 | 0.002 | 0.080 | 21 | 2100 |
| population | t0 | G0_raw_stale | replay | 0.571 | 0.333 | 0.762 | 21 | 2100 |
| population | t0 | G0_raw_stale | replay_fixed | 0.388 | 0.198 | 0.586 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.422 | 0.237 | 0.611 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | random | 0.119 | 0.016 | 0.244 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | replay | 0.571 | 0.333 | 0.762 | 21 | 2100 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.333 | 0.143 | 0.570 | 21 | 2100 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.422 | 0.237 | 0.611 | 21 | 2100 |
| population | t0 | G2_fresh_replay | random | 0.119 | 0.016 | 0.244 | 21 | 2100 |
| population | t0 | G2_fresh_replay | replay | 0.571 | 0.333 | 0.762 | 21 | 2100 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.333 | 0.143 | 0.570 | 21 | 2100 |
| population | t0 | G3L_per_language | - | 0.071 | 0.015 | 0.146 | 21 | 2100 |
| population | t0 | G3_representative | - | 0.022 | 0.000 | 0.064 | 21 | 2100 |
| population | t0 | G4_stratified | - | 0.255 | 0.098 | 0.432 | 21 | 2100 |
| population | t0 | G4_stratified_anytime | - | 0.067 | 0.002 | 0.163 | 21 | 2100 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.297 | 0.129 | 0.491 | 21 | 2100 |
| any_language | t | G0_raw_stale | cross_rendered | 0.379 | 0.200 | 0.580 | 18 | 1800 |
| any_language | t | G0_raw_stale | random | 0.141 | 0.026 | 0.283 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t | G0_raw_stale | replay_fixed | 0.167 | 0.000 | 0.333 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.655 | 0.478 | 0.837 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | random | 0.256 | 0.098 | 0.456 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay | 0.833 | 0.667 | 1.000 | 18 | 1800 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.167 | 0.000 | 0.333 | 18 | 1800 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.571 | 0.386 | 0.764 | 18 | 1800 |
| any_language | t | G2_fresh_replay | random | 0.315 | 0.149 | 0.509 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay | 0.827 | 0.658 | 0.991 | 18 | 1800 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.261 | 0.103 | 0.452 | 18 | 1800 |
| any_language | t | G3L_per_language | - | 0.122 | 0.024 | 0.244 | 18 | 1800 |
| any_language | t | G3_representative | - | 0.202 | 0.048 | 0.396 | 18 | 1800 |
| any_language | t | G4_stratified | - | 0.169 | 0.046 | 0.339 | 18 | 1800 |
| any_language | t | G4_stratified_anytime | - | 0.216 | 0.056 | 0.428 | 18 | 1800 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.173 | 0.045 | 0.338 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.234 | 0.082 | 0.410 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | random | 0.088 | 0.003 | 0.223 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay | 0.722 | 0.500 | 0.889 | 18 | 1800 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.231 | 0.064 | 0.453 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.548 | 0.338 | 0.746 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | random | 0.194 | 0.055 | 0.368 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.722 | 0.500 | 0.889 | 18 | 1800 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.222 | 0.056 | 0.443 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.548 | 0.338 | 0.746 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | random | 0.194 | 0.055 | 0.368 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay | 0.722 | 0.500 | 0.889 | 18 | 1800 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.222 | 0.056 | 0.443 | 18 | 1800 |
| any_language | t0 | G3L_per_language | - | 0.027 | 0.001 | 0.068 | 18 | 1800 |
| any_language | t0 | G3_representative | - | 0.081 | 0.000 | 0.216 | 18 | 1800 |
| any_language | t0 | G4_stratified | - | 0.197 | 0.056 | 0.394 | 18 | 1800 |
| any_language | t0 | G4_stratified_anytime | - | 0.129 | 0.003 | 0.280 | 18 | 1800 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.210 | 0.056 | 0.422 | 18 | 1800 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | cross_rendered | 0.258 | 0.093 | 0.464 | 11 | 1100 |
| en | t | G0_raw_stale | random | 0.002 | 0.000 | 0.005 | 11 | 1100 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.708 | 0.509 | 0.896 | 11 | 1100 |
| en | t | G1_stale_mcnemar | random | 0.068 | 0.009 | 0.144 | 11 | 1100 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t | G2_fresh_replay | cross_rendered | 0.581 | 0.367 | 0.799 | 11 | 1100 |
| en | t | G2_fresh_replay | random | 0.159 | 0.033 | 0.301 | 11 | 1100 |
| en | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 11 | 1100 |
| en | t | G2_fresh_replay | replay_fixed | 0.046 | 0.003 | 0.100 | 11 | 1100 |
| en | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t | G4_stratified_anytime | - | 0.004 | 0.000 | 0.007 | 11 | 1100 |
| en | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G0_raw_stale | cross_rendered | 0.293 | 0.095 | 0.508 | 11 | 1100 |
| en | t0 | G0_raw_stale | random | 0.050 | 0.000 | 0.145 | 11 | 1100 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.715 | 0.493 | 0.902 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | random | 0.157 | 0.017 | 0.366 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.715 | 0.493 | 0.902 | 11 | 1100 |
| en | t0 | G2_fresh_replay | random | 0.157 | 0.017 | 0.366 | 11 | 1100 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G3L_per_language | - | 0.006 | 0.000 | 0.019 | 11 | 1100 |
| en | t0 | G3_representative | - | 0.039 | 0.000 | 0.117 | 11 | 1100 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| en | t0 | G4_stratified_anytime | - | 0.078 | 0.000 | 0.230 | 11 | 1100 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| es | t | G0_raw_stale | cross_rendered | 0.200 | 0.062 | 0.369 | 9 | 900 |
| es | t | G0_raw_stale | random | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.657 | 0.434 | 0.884 | 9 | 900 |
| es | t | G1_stale_mcnemar | random | 0.027 | 0.002 | 0.070 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G2_fresh_replay | cross_rendered | 0.499 | 0.280 | 0.758 | 9 | 900 |
| es | t | G2_fresh_replay | random | 0.080 | 0.009 | 0.204 | 9 | 900 |
| es | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 9 | 900 |
| es | t | G2_fresh_replay | replay_fixed | 0.034 | 0.001 | 0.087 | 9 | 900 |
| es | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G4_stratified_anytime | - | 0.003 | 0.000 | 0.008 | 9 | 900 |
| es | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G0_raw_stale | cross_rendered | 0.101 | 0.003 | 0.212 | 9 | 900 |
| es | t0 | G0_raw_stale | random | 0.004 | 0.000 | 0.013 | 9 | 900 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.652 | 0.413 | 0.877 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | random | 0.102 | 0.002 | 0.282 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.652 | 0.413 | 0.877 | 9 | 900 |
| es | t0 | G2_fresh_replay | random | 0.102 | 0.002 | 0.282 | 9 | 900 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G3L_per_language | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| es | t0 | G3_representative | - | 0.003 | 0.000 | 0.010 | 9 | 900 |
| es | t0 | G4_stratified | - | 0.003 | 0.000 | 0.010 | 9 | 900 |
| es | t0 | G4_stratified_anytime | - | 0.061 | 0.000 | 0.178 | 9 | 900 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.003 | 0.000 | 0.010 | 9 | 900 |
| zh | t | G0_raw_stale | cross_rendered | 0.280 | 0.084 | 0.516 | 9 | 900 |
| zh | t | G0_raw_stale | random | 0.002 | 0.000 | 0.007 | 9 | 900 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.659 | 0.432 | 0.889 | 9 | 900 |
| zh | t | G1_stale_mcnemar | random | 0.046 | 0.002 | 0.126 | 9 | 900 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G2_fresh_replay | cross_rendered | 0.500 | 0.280 | 0.749 | 9 | 900 |
| zh | t | G2_fresh_replay | random | 0.080 | 0.009 | 0.198 | 9 | 900 |
| zh | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 9 | 900 |
| zh | t | G2_fresh_replay | replay_fixed | 0.033 | 0.000 | 0.084 | 9 | 900 |
| zh | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G4_stratified_anytime | - | 0.003 | 0.000 | 0.008 | 9 | 900 |
| zh | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.147 | 0.039 | 0.271 | 9 | 900 |
| zh | t0 | G0_raw_stale | random | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.651 | 0.403 | 0.881 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | random | 0.027 | 0.002 | 0.059 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.651 | 0.403 | 0.881 | 9 | 900 |
| zh | t0 | G2_fresh_replay | random | 0.027 | 0.002 | 0.059 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G3_representative | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G4_stratified_anytime | - | 0.006 | 0.000 | 0.017 | 9 | 900 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G0_raw_stale | cross_rendered | 0.256 | 0.074 | 0.478 | 10 | 1000 |
| hi | t | G0_raw_stale | random | 0.002 | 0.000 | 0.006 | 10 | 1000 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.681 | 0.468 | 0.884 | 10 | 1000 |
| hi | t | G1_stale_mcnemar | random | 0.056 | 0.005 | 0.130 | 10 | 1000 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G2_fresh_replay | cross_rendered | 0.540 | 0.321 | 0.773 | 10 | 1000 |
| hi | t | G2_fresh_replay | random | 0.121 | 0.016 | 0.260 | 10 | 1000 |
| hi | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 10 | 1000 |
| hi | t | G2_fresh_replay | replay_fixed | 0.050 | 0.000 | 0.112 | 10 | 1000 |
| hi | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t | G4_stratified_anytime | - | 0.003 | 0.000 | 0.008 | 10 | 1000 |
| hi | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.211 | 0.055 | 0.400 | 11 | 1100 |
| hi | t0 | G0_raw_stale | random | 0.094 | 0.000 | 0.277 | 11 | 1100 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.715 | 0.489 | 0.904 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | random | 0.182 | 0.017 | 0.413 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.715 | 0.489 | 0.904 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | random | 0.182 | 0.017 | 0.413 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t0 | G3L_per_language | - | 0.031 | 0.000 | 0.092 | 11 | 1100 |
| hi | t0 | G3_representative | - | 0.094 | 0.000 | 0.278 | 11 | 1100 |
| hi | t0 | G4_stratified | - | 0.003 | 0.000 | 0.008 | 11 | 1100 |
| hi | t0 | G4_stratified_anytime | - | 0.137 | 0.000 | 0.353 | 11 | 1100 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.003 | 0.000 | 0.008 | 11 | 1100 |
| sw | t | G0_raw_stale | cross_rendered | 0.433 | 0.184 | 0.691 | 11 | 1100 |
| sw | t | G0_raw_stale | random | 0.228 | 0.040 | 0.435 | 11 | 1100 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.722 | 0.515 | 0.913 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | random | 0.353 | 0.091 | 0.620 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| sw | t | G2_fresh_replay | cross_rendered | 0.583 | 0.357 | 0.798 | 11 | 1100 |
| sw | t | G2_fresh_replay | random | 0.369 | 0.105 | 0.636 | 11 | 1100 |
| sw | t | G2_fresh_replay | replay | 0.990 | 0.976 | 1.000 | 11 | 1100 |
| sw | t | G2_fresh_replay | replay_fixed | 0.281 | 0.042 | 0.531 | 11 | 1100 |
| sw | t | G3L_per_language | - | 0.200 | 0.039 | 0.370 | 11 | 1100 |
| sw | t | G3_representative | - | 0.330 | 0.079 | 0.583 | 11 | 1100 |
| sw | t | G4_stratified | - | 0.244 | 0.000 | 0.492 | 11 | 1100 |
| sw | t | G4_stratified_anytime | - | 0.352 | 0.089 | 0.615 | 11 | 1100 |
| sw | t | G4_stratified_fixed_alpha | - | 0.237 | 0.000 | 0.480 | 11 | 1100 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.226 | 0.047 | 0.448 | 9 | 900 |
| sw | t0 | G0_raw_stale | random | 0.056 | 0.000 | 0.167 | 9 | 900 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.658 | 0.407 | 0.893 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | random | 0.137 | 0.009 | 0.356 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.658 | 0.407 | 0.893 | 9 | 900 |
| sw | t0 | G2_fresh_replay | random | 0.137 | 0.009 | 0.356 | 9 | 900 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G3L_per_language | - | 0.008 | 0.000 | 0.023 | 9 | 900 |
| sw | t0 | G3_representative | - | 0.048 | 0.000 | 0.143 | 9 | 900 |
| sw | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| sw | t0 | G4_stratified_anytime | - | 0.096 | 0.000 | 0.276 | 9 | 900 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.197 | 0.913 | 0.123 | 0.946 | False | 0.911 | 0.132 |
| t | qwen3-8b | qwen3-8b-q8 | 0.191 | 0.896 | 0.133 | 0.960 | False | 0.897 | 0.134 |
| t | qwen3-8b | qwen3-8b-q4 | 0.176 | 0.865 | 0.147 | 0.960 | False | 0.867 | 0.149 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.202 | 0.951 | 0.054 | 0.982 | False | 0.951 | 0.050 |
| t | qwen3-8b | qwen3-8b-k2 | 0.275 | 0.900 | 0.089 | 0.957 | False | 0.897 | 0.093 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.084 | 0.944 | 0.034 | 0.896 | False | 0.943 | 0.031 |
| t | qwen3-8b | llama31-8b-bf16 | 0.249 | 0.767 | 0.228 | 0.905 | False | 0.768 | 0.226 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.115 | 0.854 | 0.086 | 0.904 | False | 0.859 | 0.086 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.084 | 0.944 | 0.041 | 0.896 | False | 0.940 | 0.043 |
| t | gemma3-12b | gemma3-12b-q8 | 0.079 | 0.900 | 0.027 | 0.939 | False | 0.899 | 0.027 |
| t | gemma3-12b | gemma3-12b-q4 | 0.115 | 0.915 | 0.024 | 0.959 | False | 0.913 | 0.019 |
| t | gemma3-12b | gemma3-12b-qat | 0.116 | 0.914 | 0.024 | 0.962 | False | 0.915 | 0.025 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.224 | 0.971 | 0.061 | 0.988 | False | 0.970 | 0.058 |
| t | gemma3-12b | gemma3-12b-k2 | 0.194 | 0.913 | 0.026 | 0.941 | False | 0.915 | 0.024 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.197 | 0.913 | 0.079 | 0.946 | False | 0.911 | 0.080 |
| t | gemma3-12b | llama31-8b-bf16 | 0.249 | 0.767 | 0.243 | 0.905 | False | 0.771 | 0.243 |
| t | llama31-8b | llama31-8b-bf16 | 0.249 | 0.767 | 0.201 | 0.905 | False | 0.766 | 0.200 |
| t | llama31-8b | llama31-8b-q8 | 0.254 | 0.800 | 0.175 | 0.877 | False | 0.802 | 0.176 |
| t | llama31-8b | llama31-8b-q4 | 0.251 | 0.794 | 0.188 | 0.883 | False | 0.799 | 0.186 |
| t | llama31-8b | llama32-3b-bf16 | 0.322 | 0.731 | 0.457 | 0.899 | False | 0.734 | 0.456 |
| t | llama31-8b | llama31-8b-k2 | 0.308 | 0.814 | 0.193 | 0.908 | False | 0.815 | 0.190 |
| t | llama31-8b | qwen3-8b-bf16 | 0.197 | 0.913 | 0.067 | 0.946 | False | 0.911 | 0.068 |
| t | llama31-8b | gemma3-12b-bf16 | 0.084 | 0.944 | 0.024 | 0.896 | False | 0.946 | 0.025 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.115 | 0.854 | 0.066 | 0.904 | False | 0.852 | 0.065 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.089 | 0.841 | 0.047 | 0.912 | False | 0.839 | 0.048 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.197 | 0.913 | 0.144 | 0.946 | False | 0.913 | 0.138 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.187 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.158 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.198 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.272 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.089 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.256 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.123 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.089 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.087 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.109 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.122 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.226 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.209 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.256 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.256 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.240 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.235 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.305 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.313 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.089 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.123 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.102 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.179 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.095 | 0.077 | 0.117 | 800 | 0.016 | 0.013 | 0.020 | 4857 | 0.376 | 364.476 |
| t | G2_fresh_replay | replay_fixed | 0.079 | 0.062 | 0.099 | 800 | 0.014 | 0.011 | 0.017 | 4857 | 0.807 | 281.673 |
| t | G3L_per_language | - | 0.300 | 0.269 | 0.333 | 800 | 0.061 | 0.055 | 0.068 | 4857 | 0.991 | 4000.000 |
| t | G3_representative | - | 0.195 | 0.169 | 0.224 | 800 | 0.035 | 0.031 | 0.041 | 4857 | 0.981 | 4000.000 |
| t | G4_stratified | - | 0.010 | 0.005 | 0.020 | 800 | 0.002 | 0.001 | 0.003 | 4857 | 0.921 | 4123.839 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 800 | 0.000 | 0.000 | 0.001 | 4857 | 0.875 | 2699.434 |
| t | G4_stratified_fixed_alpha | - | 0.099 | 0.080 | 0.121 | 800 | 0.017 | 0.014 | 0.021 | 4857 | 0.977 | 4111.888 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.404 | 344.738 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.828 | 226.228 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.988 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.990 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.898 | 4098.929 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.837 | 2747.565 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 798 | 0.000 | 0.000 | 0.001 | 4925 | 0.985 | 4087.013 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.058 | 0.213 | 0.572 | 1.000 | 18 |
| t | replay | 100 | 91.506 | 0.038 | 0.213 | 0.569 | 0.997 | 18 |
| t | replay | 200 | 133.452 | 0.032 | 0.211 | 0.569 | 0.994 | 18 |
| t | replay | 400 | 140.608 | 0.029 | 0.209 | 0.569 | 0.997 | 18 |
| t | replay | 800 | 162.379 | 0.024 | 0.206 | 0.573 | 1.000 | 18 |
| t | replay | 1600 | 189.868 | 0.021 | 0.201 | 0.570 | 0.994 | 18 |
| t | replay_fixed | 50 | 49.996 | 0.069 | 0.222 | 0.252 | 1.000 | 18 |
| t | replay_fixed | 100 | 86.257 | 0.057 | 0.220 | 0.190 |  | 18 |
| t | replay_fixed | 200 | 97.212 | 0.055 | 0.218 | 0.184 |  | 18 |
| t | replay_fixed | 400 | 104.817 | 0.053 | 0.219 | 0.173 |  | 18 |
| t | replay_fixed | 800 | 118.105 | 0.050 | 0.219 | 0.188 |  | 18 |
| t | replay_fixed | 1600 | 133.779 | 0.046 | 0.218 | 0.190 |  | 18 |
| t0 | replay | 50 | 50.000 | 0.045 | 0.285 | 0.571 | 1.000 | 18 |
| t0 | replay | 100 | 91.669 | 0.028 | 0.284 | 0.571 | 1.000 | 18 |
| t0 | replay | 200 | 126.385 | 0.021 | 0.285 | 0.571 | 1.000 | 18 |
| t0 | replay | 400 | 131.896 | 0.020 | 0.283 | 0.571 | 1.000 | 18 |
| t0 | replay | 800 | 150.625 | 0.015 | 0.280 | 0.571 | 1.000 | 18 |
| t0 | replay | 1600 | 173.248 | 0.011 | 0.277 | 0.571 | 1.000 | 18 |
| t0 | replay_fixed | 50 | 49.997 | 0.048 | 0.325 | 0.315 | 1.000 | 18 |
| t0 | replay_fixed | 100 | 79.984 | 0.038 | 0.326 | 0.332 |  | 18 |
| t0 | replay_fixed | 200 | 81.566 | 0.037 | 0.326 | 0.334 |  | 18 |
| t0 | replay_fixed | 400 | 87.695 | 0.036 | 0.326 | 0.333 |  | 18 |
| t0 | replay_fixed | 800 | 99.114 | 0.032 | 0.328 | 0.333 |  | 18 |
| t0 | replay_fixed | 1600 | 109.857 | 0.028 | 0.328 | 0.333 |  | 18 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.110 |
| t | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.110 |
| t | 0.500 | G2_fresh_replay | sw | 0.991 | 0.972 | 1.000 | 9 | 660 | 0.110 |
| t | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.110 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.110 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.110 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.214 | 0.000 | 0.472 | 9 | 660 | 0.110 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.110 |
| t | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.124 |
| t | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.124 |
| t | 0.700 | G2_fresh_replay | sw | 0.987 | 0.969 | 1.000 | 9 | 660 | 0.124 |
| t | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.124 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.124 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.124 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.220 | 0.000 | 0.472 | 9 | 660 | 0.124 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.124 |
| t | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.206 |
| t | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.206 |
| t | 0.900 | G2_fresh_replay | sw | 0.989 | 0.970 | 1.000 | 9 | 660 | 0.206 |
| t | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.206 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.206 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.206 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.223 | 0.000 | 0.480 | 9 | 660 | 0.206 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.206 |
| t | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.414 |
| t | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.414 |
| t | 0.970 | G2_fresh_replay | sw | 0.996 | 0.991 | 1.000 | 9 | 660 | 0.414 |
| t | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.414 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.414 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.414 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.223 | 0.000 | 0.474 | 9 | 660 | 0.414 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.414 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.116 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.116 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.116 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.116 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.116 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 9 | 660 | 0.116 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.116 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.116 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.128 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.128 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.128 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.128 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.128 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 9 | 660 | 0.128 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.128 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.128 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.207 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.207 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.207 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.207 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.006 | 0.000 | 0.019 | 8 | 540 | 0.207 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.006 | 0.000 | 0.017 | 9 | 660 | 0.207 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.207 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.207 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.414 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.414 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.414 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.414 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.010 | 0.000 | 0.031 | 8 | 540 | 0.414 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.069 | 0.000 | 0.187 | 9 | 660 | 0.414 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.414 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.414 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.001 | 0.000 | 0.004 | 9 | 440 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | hi | 0.002 | 0.000 | 0.005 | 8 | 400 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | sw | 0.345 | 0.094 | 0.633 | 9 | 440 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 1000 |  | zh | 0.002 | 0.000 | 0.005 | 7 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | sw | 0.331 | 0.089 | 0.608 | 9 | 440 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | sw | 0.301 | 0.086 | 0.548 | 9 | 440 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 4000 |  | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | sw | 0.281 | 0.083 | 0.509 | 9 | 440 | 0.050 | 0.026 | 0.096 | 160 |
| t | G3_representative | 8000 |  | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.050 | 0.026 | 0.096 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.254 | 0.000 | 0.542 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.014 | 0.003 | 0.028 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.009 | 0.000 | 0.022 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.013 | 0.000 | 0.031 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.259 | 0.017 | 0.547 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.007 | 0.000 | 0.021 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.022 | 0.000 | 0.056 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.006 | 0.000 | 0.019 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.025 | 0.000 | 0.062 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.248 | 0.017 | 0.522 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.007 | 0.000 | 0.021 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.254 | 0.000 | 0.542 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.219 | 0.000 | 0.461 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.225 | 0.000 | 0.481 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.220 | 0.000 | 0.464 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.199 | 0.000 | 0.419 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.180 | 0.000 | 0.378 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.198 | 0.000 | 0.414 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.116 | 0.000 | 0.236 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.119 | 0.000 | 0.242 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.069 | 0.000 | 0.203 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.025 | 0.000 | 0.069 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.133 | 0.003 | 0.356 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.089 | 0.000 | 0.261 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.004 | 0.000 | 0.011 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.044 | 0.000 | 0.133 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.114 | 0.000 | 0.336 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.057 | 0.000 | 0.171 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.006 | 0.000 | 0.017 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.111 | 0.000 | 0.333 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.007 | 0.000 | 0.021 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.111 | 0.000 | 0.333 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.041 | 0.000 | 0.122 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.036 | 0.000 | 0.108 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.059 | 0.000 | 0.178 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.053 | 0.000 | 0.158 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.044 | 0.000 | 0.131 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.039 | 0.000 | 0.117 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.011 | 0.000 | 0.033 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.009 | 0.000 | 0.028 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.008 | 0.000 | 0.025 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.016 | 0.000 | 0.047 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.014 | 0.000 | 0.042 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.000 | 0.002 | 0.000 | 0.002 | 0.000 |
| hi | 0.000 | 0.002 | 0.002 | 0.011 | 0.002 |
| sw | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| zh | 0.009 | 0.007 | 0.000 | 0.012 | 0.004 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.000 | 0.078 | 0.010 | 0.003 | 0.017 |
| es | 0.247 | 0.002 | 0.020 | 0.008 | 0.083 |
| hi | 0.250 | 0.187 | 0.005 | 0.177 | 0.176 |
| sw | 0.274 | 0.302 | 0.347 | 0.000 | 0.367 |
| zh | 0.120 | 0.230 | 0.003 | 0.005 | 0.006 |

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
| en | 0.000 | 0.111 | 0.000 | 0.000 | 0.000 |
| es | 0.182 | 0.000 | 0.000 | 0.000 | 0.111 |
| hi | 0.273 | 0.000 | 0.000 | 0.333 | 0.222 |
| sw | 0.364 | 0.444 | 0.364 | 0.000 | 0.333 |
| zh | 0.000 | 0.111 | 0.000 | 0.000 | 0.000 |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.950 | 0.183 | 0.839 |
| model_swap | 1.000 | 0.558 | 0.278 | 0.644 |
| quantization | 0.317 | 0.400 | 0.139 | 0.228 |
| retriever | 1.000 | 0.994 | 0.244 |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.883 | 0.350 | 0.944 |
| model_swap | 0.983 | 0.708 | 0.333 | 0.944 |
| quantization | 0.994 | 0.839 | 0.367 | 0.944 |
| retriever | 1.000 | 0.822 | 0.278 |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 0.628 | 0.933 |
| model_swap | 0.992 | 0.933 | 0.633 | 0.633 |
| quantization | 0.033 | 0.067 | 0.011 | 0.028 |
| retriever | 0.975 | 1.000 | 0.372 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.994 | 0.050 | 0.994 |
| model_swap | 0.667 | 0.658 | 0.500 | 0.678 |
| quantization | 0.263 | 0.328 | 0.000 | 0.033 |
| retriever | 0.667 | 1.000 | 0.500 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.972 | 0.392 | 0.994 |
| model_swap | 0.594 | 0.958 | 0.383 | 0.989 |
| quantization | 0.717 | 0.967 | 0.392 | 0.983 |
| retriever | 0.628 | 0.956 | 0.383 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 0.956 |
| quantization | 0.267 | 0.211 | 0.000 | 0.061 |
| retriever | 1.000 | 1.000 | 1.000 |  |
