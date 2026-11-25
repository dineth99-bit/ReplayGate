# Results summary

Bank source: **models**. alpha = 0.05, eps = 0.01, eps_lang = 0.02. All deltas are changes in failure rate (positive = worse).

## True per-language change for each release pair

| mode | group | pair | mechanism | d_pop | d_en | d_es | d_zh | d_hi | d_sw |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | -0.002 | -0.004 | 0.009 | 0.000 | 0.032 | -0.009 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.030 | -0.024 | -0.080 | 0.004 | -0.090 | -0.016 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.002 | 0.013 | -0.046 | 0.002 | -0.157 | 0.042 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.080 | 0.083 | 0.073 | 0.079 | 0.069 | -0.019 |
| t | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.196 | 0.283 | -0.144 | -0.037 | -0.313 | -0.203 |
| t | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.044 | 0.052 | 0.001 | 0.106 | -0.094 | -0.026 |
| t | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.080 | -0.062 | -0.171 | -0.043 | -0.297 | -0.108 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | 0.019 | 0.023 | 0.007 | -0.001 | -0.003 | 0.001 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.082 | 0.100 | 0.020 | 0.016 | 0.032 | -0.106 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.018 | 0.014 | 0.043 | 0.017 | 0.016 | 0.083 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.013 | -0.059 | 0.551 | 0.139 | 0.127 | 0.116 |
| t | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | -0.015 | -0.041 | 0.087 | 0.100 | 0.091 | 0.069 |
| t | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.196 | -0.283 | 0.144 | 0.037 | 0.313 | 0.203 |
| t | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | -0.152 | -0.231 | 0.146 | 0.142 | 0.219 | 0.178 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | 0.001 | 0.001 | 0.002 | -0.006 | -0.010 | 0.031 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | 0.015 | 0.018 | -0.006 | 0.003 | 0.020 | 0.030 |
| t | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.080 | 0.070 | 0.148 | 0.077 | 0.127 | 0.144 |
| t | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.076 | 0.079 | 0.080 | 0.069 | 0.043 | 0.051 |
| t | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.044 | -0.052 | -0.001 | -0.106 | 0.094 | 0.026 |
| t | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | 0.152 | 0.231 | -0.146 | -0.142 | -0.219 | -0.178 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | -0.012 | -0.016 | 0.007 | 0.014 | -0.013 | -0.027 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.080 | 0.062 | 0.171 | 0.043 | 0.297 | 0.108 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q8 | quantization | 0.007 | 0.007 | 0.013 | 0.000 | 0.007 | 0.020 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-q4 | quantization | -0.025 | -0.020 | -0.087 | 0.000 | -0.067 | 0.013 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-4b-bf16 | model_size | 0.013 | 0.027 | -0.053 | 0.000 | -0.147 | 0.073 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-8b-k2 | retriever | 0.093 | 0.100 | 0.073 | 0.080 | 0.053 | 0.013 |
| t0 | qwen3-8b | qwen3-8b-bf16->gemma3-12b-bf16 | model_swap | 0.219 | 0.313 | -0.153 | -0.033 | -0.313 | -0.233 |
| t0 | qwen3-8b | qwen3-8b-bf16->llama31-8b-bf16 | model_swap | 0.071 | 0.087 | 0.000 | 0.100 | -0.133 | 0.027 |
| t0 | qwen3-8b | qwen3-8b-bf16->qwen3-30b-a3b-q8 | model_swap | -0.062 | -0.040 | -0.167 | -0.040 | -0.307 | -0.100 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q8 | quantization | -0.001 | 0.000 | -0.007 | -0.007 | -0.020 | 0.027 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-q4 | quantization | 0.056 | 0.067 | 0.027 | 0.007 | 0.040 | -0.060 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-qat | quantization | 0.008 | 0.007 | 0.020 | 0.007 | 0.013 | 0.020 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-4b-bf16 | model_size | 0.018 | -0.053 | 0.540 | 0.140 | 0.133 | 0.187 |
| t0 | gemma3-12b | gemma3-12b-bf16->gemma3-12b-k2 | retriever | -0.009 | -0.033 | 0.093 | 0.093 | 0.080 | 0.087 |
| t0 | gemma3-12b | gemma3-12b-bf16->qwen3-8b-bf16 | model_swap | -0.219 | -0.313 | 0.153 | 0.033 | 0.313 | 0.233 |
| t0 | gemma3-12b | gemma3-12b-bf16->llama31-8b-bf16 | model_swap | -0.149 | -0.227 | 0.153 | 0.133 | 0.180 | 0.260 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q8 | quantization | -0.016 | -0.020 | 0.000 | 0.000 | 0.007 | 0.007 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-q4 | quantization | -0.021 | -0.027 | -0.013 | 0.013 | 0.020 | -0.013 |
| t0 | llama31-8b | llama31-8b-bf16->llama32-3b-bf16 | model_size | 0.050 | 0.040 | 0.107 | 0.047 | 0.100 | 0.113 |
| t0 | llama31-8b | llama31-8b-bf16->llama31-8b-k2 | retriever | 0.057 | 0.053 | 0.067 | 0.073 | 0.093 | 0.060 |
| t0 | llama31-8b | llama31-8b-bf16->qwen3-8b-bf16 | model_swap | -0.071 | -0.087 | 0.000 | -0.100 | 0.133 | -0.027 |
| t0 | llama31-8b | llama31-8b-bf16->gemma3-12b-bf16 | model_swap | 0.149 | 0.227 | -0.153 | -0.133 | -0.180 | -0.260 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-30b-a3b-q4 | quantization | -0.022 | -0.027 | -0.007 | 0.007 | -0.013 | 0.013 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8->qwen3-8b-bf16 | model_size | 0.062 | 0.040 | 0.167 | 0.040 | 0.307 | 0.100 |

## A/A false-block rate (Wilson 95% CI)

| mode | gate | policy | rate | ci_low | ci_high | n |
|---|---|---|---|---|---|---|
| t | G0_raw_stale | cross_rendered | 0.019 | 0.014 | 0.027 | 2000 |
| t | G0_raw_stale | random | 0.432 | 0.410 | 0.454 | 2000 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G0_raw_stale | replay_fixed | 0.996 | 0.992 | 0.998 | 2000 |
| t | G1_stale_mcnemar | cross_rendered | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | random | 0.082 | 0.071 | 0.095 | 2000 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.002 | 2000 |
| t | G1_stale_mcnemar | replay_fixed | 0.882 | 0.867 | 0.895 | 2000 |
| t | G2_fresh_replay | cross_rendered | 0.026 | 0.020 | 0.034 | 2000 |
| t | G2_fresh_replay | random | 0.016 | 0.011 | 0.022 | 2000 |
| t | G2_fresh_replay | replay | 0.029 | 0.023 | 0.037 | 2000 |
| t | G2_fresh_replay | replay_fixed | 0.014 | 0.010 | 0.020 | 2000 |
| t | G3L_per_language | - | 0.097 | 0.085 | 0.111 | 2000 |
| t | G3_representative | - | 0.046 | 0.038 | 0.056 | 2000 |
| t | G4_stratified | - | 0.013 | 0.009 | 0.020 | 2000 |
| t | G4_stratified_anytime | - | 0.001 | 0.000 | 0.004 | 2000 |
| t | G4_stratified_fixed_alpha | - | 0.021 | 0.015 | 0.028 | 2000 |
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
| t | G0_raw_stale | cross_rendered | 0.307 | 0.100 | 0.538 | 12 | 1200 |
| t | G0_raw_stale | random | 0.943 | 0.852 | 0.997 | 12 | 1200 |
| t | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G1_stale_mcnemar | cross_rendered | 0.172 | 0.000 | 0.407 | 12 | 1200 |
| t | G1_stale_mcnemar | random | 0.698 | 0.485 | 0.886 | 12 | 1200 |
| t | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| t | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| t | G2_fresh_replay | cross_rendered | 0.275 | 0.074 | 0.516 | 12 | 1200 |
| t | G2_fresh_replay | random | 0.544 | 0.326 | 0.761 | 12 | 1200 |
| t | G2_fresh_replay | replay | 0.006 | 0.000 | 0.017 | 12 | 1200 |
| t | G2_fresh_replay | replay_fixed | 0.677 | 0.437 | 0.892 | 12 | 1200 |
| t | G3L_per_language | - | 0.929 | 0.823 | 0.997 | 12 | 1200 |
| t | G3_representative | - | 0.813 | 0.603 | 1.000 | 12 | 1200 |
| t | G4_stratified | - | 0.873 | 0.693 | 0.990 | 12 | 1200 |
| t | G4_stratified_anytime | - | 0.788 | 0.582 | 0.956 | 12 | 1200 |
| t | G4_stratified_fixed_alpha | - | 0.887 | 0.723 | 0.987 | 12 | 1200 |
| t0 | G0_raw_stale | cross_rendered | 0.430 | 0.173 | 0.693 | 10 | 1000 |
| t0 | G0_raw_stale | random | 0.911 | 0.750 | 1.000 | 10 | 1000 |
| t0 | G0_raw_stale | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G0_raw_stale | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G1_stale_mcnemar | cross_rendered | 0.221 | 0.018 | 0.498 | 10 | 1000 |
| t0 | G1_stale_mcnemar | random | 0.680 | 0.439 | 0.879 | 10 | 1000 |
| t0 | G1_stale_mcnemar | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G1_stale_mcnemar | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G2_fresh_replay | cross_rendered | 0.221 | 0.018 | 0.498 | 10 | 1000 |
| t0 | G2_fresh_replay | random | 0.680 | 0.439 | 0.879 | 10 | 1000 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| t0 | G2_fresh_replay | replay_fixed | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G3L_per_language | - | 0.990 | 0.970 | 1.000 | 10 | 1000 |
| t0 | G3_representative | - | 0.864 | 0.660 | 1.000 | 10 | 1000 |
| t0 | G4_stratified | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| t0 | G4_stratified_anytime | - | 0.913 | 0.750 | 1.000 | 10 | 1000 |
| t0 | G4_stratified_fixed_alpha | - | 1.000 | 1.000 | 1.000 | 10 | 1000 |

## Estimand disagreement

| truth_label | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| population | t | G0_raw_stale | cross_rendered | 0.455 | 0.265 | 0.648 | 20 | 2000 |
| population | t | G0_raw_stale | random | 0.120 | 0.031 | 0.244 | 20 | 2000 |
| population | t | G0_raw_stale | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G0_raw_stale | replay_fixed | 0.400 | 0.200 | 0.600 | 20 | 2000 |
| population | t | G1_stale_mcnemar | cross_rendered | 0.498 | 0.262 | 0.703 | 20 | 2000 |
| population | t | G1_stale_mcnemar | random | 0.194 | 0.065 | 0.342 | 20 | 2000 |
| population | t | G1_stale_mcnemar | replay | 0.600 | 0.400 | 0.800 | 20 | 2000 |
| population | t | G1_stale_mcnemar | replay_fixed | 0.396 | 0.197 | 0.600 | 20 | 2000 |
| population | t | G2_fresh_replay | cross_rendered | 0.442 | 0.237 | 0.650 | 20 | 2000 |
| population | t | G2_fresh_replay | random | 0.274 | 0.113 | 0.445 | 20 | 2000 |
| population | t | G2_fresh_replay | replay | 0.597 | 0.392 | 0.799 | 20 | 2000 |
| population | t | G2_fresh_replay | replay_fixed | 0.436 | 0.254 | 0.633 | 20 | 2000 |
| population | t | G3L_per_language | - | 0.298 | 0.126 | 0.483 | 20 | 2000 |
| population | t | G3_representative | - | 0.112 | 0.000 | 0.254 | 20 | 2000 |
| population | t | G4_stratified | - | 0.298 | 0.129 | 0.484 | 20 | 2000 |
| population | t | G4_stratified_anytime | - | 0.311 | 0.129 | 0.506 | 20 | 2000 |
| population | t | G4_stratified_fixed_alpha | - | 0.312 | 0.150 | 0.493 | 20 | 2000 |
| population | t0 | G0_raw_stale | cross_rendered | 0.347 | 0.166 | 0.520 | 20 | 2000 |
| population | t0 | G0_raw_stale | random | 0.092 | 0.003 | 0.224 | 20 | 2000 |
| population | t0 | G0_raw_stale | replay | 0.500 | 0.300 | 0.700 | 20 | 2000 |
| population | t0 | G0_raw_stale | replay_fixed | 0.486 | 0.286 | 0.700 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | cross_rendered | 0.392 | 0.194 | 0.593 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | random | 0.162 | 0.044 | 0.306 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | replay | 0.500 | 0.300 | 0.700 | 20 | 2000 |
| population | t0 | G1_stale_mcnemar | replay_fixed | 0.400 | 0.200 | 0.600 | 20 | 2000 |
| population | t0 | G2_fresh_replay | cross_rendered | 0.392 | 0.194 | 0.593 | 20 | 2000 |
| population | t0 | G2_fresh_replay | random | 0.162 | 0.044 | 0.306 | 20 | 2000 |
| population | t0 | G2_fresh_replay | replay | 0.500 | 0.300 | 0.700 | 20 | 2000 |
| population | t0 | G2_fresh_replay | replay_fixed | 0.400 | 0.200 | 0.600 | 20 | 2000 |
| population | t0 | G3L_per_language | - | 0.261 | 0.107 | 0.446 | 20 | 2000 |
| population | t0 | G3_representative | - | 0.071 | 0.001 | 0.173 | 20 | 2000 |
| population | t0 | G4_stratified | - | 0.354 | 0.166 | 0.566 | 20 | 2000 |
| population | t0 | G4_stratified_anytime | - | 0.204 | 0.059 | 0.374 | 20 | 2000 |
| population | t0 | G4_stratified_fixed_alpha | - | 0.376 | 0.182 | 0.583 | 20 | 2000 |
| any_language | t | G0_raw_stale | cross_rendered | 0.726 | 0.554 | 0.873 | 20 | 2000 |
| any_language | t | G0_raw_stale | random | 0.265 | 0.115 | 0.428 | 20 | 2000 |
| any_language | t | G0_raw_stale | replay | 0.950 | 0.850 | 1.000 | 20 | 2000 |
| any_language | t | G0_raw_stale | replay_fixed | 0.050 | 0.000 | 0.150 | 20 | 2000 |
| any_language | t | G1_stale_mcnemar | cross_rendered | 0.845 | 0.687 | 0.987 | 20 | 2000 |
| any_language | t | G1_stale_mcnemar | random | 0.516 | 0.327 | 0.697 | 20 | 2000 |
| any_language | t | G1_stale_mcnemar | replay | 0.950 | 0.850 | 1.000 | 20 | 2000 |
| any_language | t | G1_stale_mcnemar | replay_fixed | 0.051 | 0.000 | 0.152 | 20 | 2000 |
| any_language | t | G2_fresh_replay | cross_rendered | 0.775 | 0.598 | 0.924 | 20 | 2000 |
| any_language | t | G2_fresh_replay | random | 0.622 | 0.429 | 0.797 | 20 | 2000 |
| any_language | t | G2_fresh_replay | replay | 0.943 | 0.839 | 0.998 | 20 | 2000 |
| any_language | t | G2_fresh_replay | replay_fixed | 0.373 | 0.192 | 0.565 | 20 | 2000 |
| any_language | t | G3L_per_language | - | 0.127 | 0.038 | 0.229 | 20 | 2000 |
| any_language | t | G3_representative | - | 0.448 | 0.245 | 0.648 | 20 | 2000 |
| any_language | t | G4_stratified | - | 0.187 | 0.058 | 0.344 | 20 | 2000 |
| any_language | t | G4_stratified_anytime | - | 0.289 | 0.120 | 0.479 | 20 | 2000 |
| any_language | t | G4_stratified_fixed_alpha | - | 0.171 | 0.052 | 0.318 | 20 | 2000 |
| any_language | t0 | G0_raw_stale | cross_rendered | 0.592 | 0.395 | 0.776 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | random | 0.309 | 0.102 | 0.545 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G0_raw_stale | replay_fixed | 0.080 | 0.000 | 0.223 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | cross_rendered | 0.797 | 0.606 | 0.966 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | random | 0.510 | 0.296 | 0.721 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G1_stale_mcnemar | replay_fixed | 0.125 | 0.000 | 0.312 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | cross_rendered | 0.797 | 0.606 | 0.966 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | random | 0.510 | 0.296 | 0.721 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay | 0.938 | 0.812 | 1.000 | 16 | 1600 |
| any_language | t0 | G2_fresh_replay | replay_fixed | 0.125 | 0.000 | 0.312 | 16 | 1600 |
| any_language | t0 | G3L_per_language | - | 0.041 | 0.000 | 0.112 | 16 | 1600 |
| any_language | t0 | G3_representative | - | 0.394 | 0.168 | 0.623 | 16 | 1600 |
| any_language | t0 | G4_stratified | - | 0.115 | 0.000 | 0.292 | 16 | 1600 |
| any_language | t0 | G4_stratified_anytime | - | 0.167 | 0.026 | 0.338 | 16 | 1600 |
| any_language | t0 | G4_stratified_fixed_alpha | - | 0.117 | 0.000 | 0.296 | 16 | 1600 |

## Language-blind miss rate

| language | mode | gate | policy | rate | ci_low | ci_high | n_pairs | n_replicates |
|---|---|---|---|---|---|---|---|---|
| en | t | G0_raw_stale | cross_rendered | 0.710 | 0.451 | 0.924 | 9 | 900 |
| en | t | G0_raw_stale | random | 0.008 | 0.000 | 0.018 | 9 | 900 |
| en | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | cross_rendered | 0.879 | 0.666 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | random | 0.208 | 0.049 | 0.399 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G2_fresh_replay | cross_rendered | 0.748 | 0.486 | 0.980 | 9 | 900 |
| en | t | G2_fresh_replay | random | 0.388 | 0.171 | 0.613 | 9 | 900 |
| en | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 9 | 900 |
| en | t | G2_fresh_replay | replay_fixed | 0.319 | 0.081 | 0.604 | 9 | 900 |
| en | t | G3L_per_language | - | 0.004 | 0.000 | 0.013 | 9 | 900 |
| en | t | G3_representative | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t | G4_stratified | - | 0.013 | 0.000 | 0.040 | 9 | 900 |
| en | t | G4_stratified_anytime | - | 0.064 | 0.003 | 0.176 | 9 | 900 |
| en | t | G4_stratified_fixed_alpha | - | 0.018 | 0.000 | 0.053 | 9 | 900 |
| en | t0 | G0_raw_stale | cross_rendered | 0.633 | 0.371 | 0.888 | 9 | 900 |
| en | t0 | G0_raw_stale | random | 0.099 | 0.003 | 0.274 | 9 | 900 |
| en | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t0 | G1_stale_mcnemar | cross_rendered | 0.866 | 0.654 | 0.998 | 9 | 900 |
| en | t0 | G1_stale_mcnemar | random | 0.356 | 0.143 | 0.612 | 9 | 900 |
| en | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t0 | G2_fresh_replay | cross_rendered | 0.866 | 0.654 | 0.998 | 9 | 900 |
| en | t0 | G2_fresh_replay | random | 0.356 | 0.143 | 0.612 | 9 | 900 |
| en | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| en | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t0 | G3L_per_language | - | 0.011 | 0.000 | 0.033 | 9 | 900 |
| en | t0 | G3_representative | - | 0.076 | 0.000 | 0.227 | 9 | 900 |
| en | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| en | t0 | G4_stratified_anytime | - | 0.097 | 0.000 | 0.274 | 9 | 900 |
| en | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G0_raw_stale | cross_rendered | 0.511 | 0.290 | 0.732 | 9 | 900 |
| es | t | G0_raw_stale | random | 0.224 | 0.012 | 0.491 | 9 | 900 |
| es | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | cross_rendered | 0.767 | 0.462 | 0.993 | 9 | 900 |
| es | t | G1_stale_mcnemar | random | 0.422 | 0.124 | 0.718 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t | G2_fresh_replay | cross_rendered | 0.622 | 0.350 | 0.876 | 9 | 900 |
| es | t | G2_fresh_replay | random | 0.467 | 0.148 | 0.784 | 9 | 900 |
| es | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 9 | 900 |
| es | t | G2_fresh_replay | replay_fixed | 0.028 | 0.002 | 0.066 | 9 | 900 |
| es | t | G3L_per_language | - | 0.032 | 0.000 | 0.097 | 9 | 900 |
| es | t | G3_representative | - | 0.480 | 0.187 | 0.773 | 9 | 900 |
| es | t | G4_stratified | - | 0.058 | 0.000 | 0.171 | 9 | 900 |
| es | t | G4_stratified_anytime | - | 0.128 | 0.003 | 0.353 | 9 | 900 |
| es | t | G4_stratified_fixed_alpha | - | 0.041 | 0.000 | 0.123 | 9 | 900 |
| es | t0 | G0_raw_stale | cross_rendered | 0.397 | 0.200 | 0.607 | 9 | 900 |
| es | t0 | G0_raw_stale | random | 0.229 | 0.000 | 0.556 | 9 | 900 |
| es | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | cross_rendered | 0.750 | 0.456 | 0.972 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | random | 0.394 | 0.126 | 0.686 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G2_fresh_replay | cross_rendered | 0.750 | 0.456 | 0.972 | 9 | 900 |
| es | t0 | G2_fresh_replay | random | 0.394 | 0.126 | 0.686 | 9 | 900 |
| es | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| es | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G3_representative | - | 0.407 | 0.109 | 0.736 | 9 | 900 |
| es | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| es | t0 | G4_stratified_anytime | - | 0.026 | 0.002 | 0.063 | 9 | 900 |
| es | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G0_raw_stale | cross_rendered | 0.517 | 0.281 | 0.740 | 9 | 900 |
| zh | t | G0_raw_stale | random | 0.217 | 0.012 | 0.489 | 9 | 900 |
| zh | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G1_stale_mcnemar | cross_rendered | 0.767 | 0.459 | 0.987 | 9 | 900 |
| zh | t | G1_stale_mcnemar | random | 0.397 | 0.126 | 0.686 | 9 | 900 |
| zh | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G2_fresh_replay | cross_rendered | 0.622 | 0.337 | 0.864 | 9 | 900 |
| zh | t | G2_fresh_replay | random | 0.446 | 0.146 | 0.752 | 9 | 900 |
| zh | t | G2_fresh_replay | replay | 0.999 | 0.997 | 1.000 | 9 | 900 |
| zh | t | G2_fresh_replay | replay_fixed | 0.026 | 0.000 | 0.061 | 9 | 900 |
| zh | t | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t | G3_representative | - | 0.373 | 0.111 | 0.667 | 9 | 900 |
| zh | t | G4_stratified | - | 0.001 | 0.000 | 0.003 | 9 | 900 |
| zh | t | G4_stratified_anytime | - | 0.022 | 0.003 | 0.051 | 9 | 900 |
| zh | t | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | cross_rendered | 0.388 | 0.197 | 0.573 | 9 | 900 |
| zh | t0 | G0_raw_stale | random | 0.232 | 0.007 | 0.556 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | cross_rendered | 0.750 | 0.447 | 0.971 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | random | 0.407 | 0.140 | 0.699 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | cross_rendered | 0.750 | 0.447 | 0.971 | 9 | 900 |
| zh | t0 | G2_fresh_replay | random | 0.407 | 0.140 | 0.699 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 9 | 900 |
| zh | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G3L_per_language | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G3_representative | - | 0.407 | 0.111 | 0.733 | 9 | 900 |
| zh | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| zh | t0 | G4_stratified_anytime | - | 0.020 | 0.000 | 0.056 | 9 | 900 |
| zh | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 9 | 900 |
| hi | t | G0_raw_stale | cross_rendered | 0.603 | 0.382 | 0.814 | 11 | 1100 |
| hi | t | G0_raw_stale | random | 0.301 | 0.087 | 0.555 | 11 | 1100 |
| hi | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | cross_rendered | 0.809 | 0.558 | 0.995 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | random | 0.445 | 0.182 | 0.732 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 11 | 1100 |
| hi | t | G1_stale_mcnemar | replay_fixed | 0.002 | 0.000 | 0.005 | 11 | 1100 |
| hi | t | G2_fresh_replay | cross_rendered | 0.691 | 0.447 | 0.910 | 11 | 1100 |
| hi | t | G2_fresh_replay | random | 0.514 | 0.245 | 0.788 | 11 | 1100 |
| hi | t | G2_fresh_replay | replay | 0.998 | 0.995 | 1.000 | 11 | 1100 |
| hi | t | G2_fresh_replay | replay_fixed | 0.237 | 0.050 | 0.461 | 11 | 1100 |
| hi | t | G3L_per_language | - | 0.056 | 0.000 | 0.167 | 11 | 1100 |
| hi | t | G3_representative | - | 0.487 | 0.215 | 0.793 | 11 | 1100 |
| hi | t | G4_stratified | - | 0.095 | 0.001 | 0.272 | 11 | 1100 |
| hi | t | G4_stratified_anytime | - | 0.122 | 0.011 | 0.306 | 11 | 1100 |
| hi | t | G4_stratified_fixed_alpha | - | 0.080 | 0.000 | 0.240 | 11 | 1100 |
| hi | t0 | G0_raw_stale | cross_rendered | 0.457 | 0.236 | 0.675 | 10 | 1000 |
| hi | t0 | G0_raw_stale | random | 0.306 | 0.018 | 0.606 | 10 | 1000 |
| hi | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t0 | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | cross_rendered | 0.775 | 0.498 | 0.975 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | random | 0.455 | 0.186 | 0.733 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t0 | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | cross_rendered | 0.775 | 0.498 | 0.975 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | random | 0.455 | 0.186 | 0.733 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| hi | t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G3L_per_language | - | 0.003 | 0.000 | 0.009 | 10 | 1000 |
| hi | t0 | G3_representative | - | 0.466 | 0.168 | 0.764 | 10 | 1000 |
| hi | t0 | G4_stratified | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| hi | t0 | G4_stratified_anytime | - | 0.088 | 0.005 | 0.223 | 10 | 1000 |
| hi | t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.000 | 10 | 1000 |
| sw | t | G0_raw_stale | cross_rendered | 0.652 | 0.431 | 0.854 | 12 | 1200 |
| sw | t | G0_raw_stale | random | 0.398 | 0.192 | 0.622 | 12 | 1200 |
| sw | t | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t | G0_raw_stale | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | cross_rendered | 0.825 | 0.588 | 0.995 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | random | 0.634 | 0.398 | 0.862 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 12 | 1200 |
| sw | t | G1_stale_mcnemar | replay_fixed | 0.000 | 0.000 | 0.000 | 12 | 1200 |
| sw | t | G2_fresh_replay | cross_rendered | 0.713 | 0.476 | 0.913 | 12 | 1200 |
| sw | t | G2_fresh_replay | random | 0.676 | 0.430 | 0.915 | 12 | 1200 |
| sw | t | G2_fresh_replay | replay | 0.989 | 0.974 | 1.000 | 12 | 1200 |
| sw | t | G2_fresh_replay | replay_fixed | 0.247 | 0.027 | 0.481 | 12 | 1200 |
| sw | t | G3L_per_language | - | 0.157 | 0.035 | 0.298 | 12 | 1200 |
| sw | t | G3_representative | - | 0.664 | 0.422 | 0.882 | 12 | 1200 |
| sw | t | G4_stratified | - | 0.205 | 0.015 | 0.427 | 12 | 1200 |
| sw | t | G4_stratified_anytime | - | 0.354 | 0.116 | 0.597 | 12 | 1200 |
| sw | t | G4_stratified_fixed_alpha | - | 0.173 | 0.000 | 0.385 | 12 | 1200 |
| sw | t0 | G0_raw_stale | cross_rendered | 0.520 | 0.293 | 0.752 | 10 | 1000 |
| sw | t0 | G0_raw_stale | random | 0.387 | 0.109 | 0.680 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G0_raw_stale | replay_fixed | 0.028 | 0.000 | 0.084 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | cross_rendered | 0.783 | 0.507 | 0.981 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | random | 0.566 | 0.287 | 0.844 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G1_stale_mcnemar | replay_fixed | 0.100 | 0.000 | 0.300 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | cross_rendered | 0.783 | 0.507 | 0.981 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | random | 0.566 | 0.287 | 0.844 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay | 1.000 | 1.000 | 1.000 | 10 | 1000 |
| sw | t0 | G2_fresh_replay | replay_fixed | 0.100 | 0.000 | 0.300 | 10 | 1000 |
| sw | t0 | G3L_per_language | - | 0.062 | 0.000 | 0.166 | 10 | 1000 |
| sw | t0 | G3_representative | - | 0.531 | 0.264 | 0.802 | 10 | 1000 |
| sw | t0 | G4_stratified | - | 0.084 | 0.000 | 0.252 | 10 | 1000 |
| sw | t0 | G4_stratified_anytime | - | 0.197 | 0.016 | 0.457 | 10 | 1000 |
| sw | t0 | G4_stratified_fixed_alpha | - | 0.087 | 0.000 | 0.261 | 10 | 1000 |

## Regression to the mean: predicted vs observed rerun fail rate on replay suites

| mode | group | config | traffic_fail_rate | predicted_rerun_fail_rate_on_replay | predicted_rerun_fail_rate_on_fixed | small_window_approx_Ep2_over_Ep | deterministic | observed_rerun_fail_rate_on_replay | observed_rerun_fail_rate_on_fixed |
|---|---|---|---|---|---|---|---|---|---|
| t | qwen3-8b | qwen3-8b-bf16 | 0.203 | 0.905 | 0.139 | 0.944 | False | 0.903 | 0.140 |
| t | qwen3-8b | qwen3-8b-q8 | 0.197 | 0.892 | 0.153 | 0.958 | False | 0.892 | 0.151 |
| t | qwen3-8b | qwen3-8b-q4 | 0.177 | 0.857 | 0.161 | 0.959 | False | 0.861 | 0.163 |
| t | qwen3-8b | qwen3-4b-bf16 | 0.202 | 0.951 | 0.045 | 0.982 | False | 0.952 | 0.045 |
| t | qwen3-8b | qwen3-8b-k2 | 0.281 | 0.889 | 0.127 | 0.956 | False | 0.887 | 0.123 |
| t | qwen3-8b | gemma3-12b-bf16 | 0.408 | 0.831 | 0.107 | 0.898 | False | 0.833 | 0.104 |
| t | qwen3-8b | llama31-8b-bf16 | 0.249 | 0.767 | 0.228 | 0.905 | False | 0.770 | 0.231 |
| t | qwen3-8b | qwen3-30b-a3b-q8 | 0.115 | 0.854 | 0.086 | 0.904 | False | 0.850 | 0.085 |
| t | gemma3-12b | gemma3-12b-bf16 | 0.408 | 0.831 | 0.088 | 0.898 | False | 0.832 | 0.088 |
| t | gemma3-12b | gemma3-12b-q8 | 0.445 | 0.829 | 0.064 | 0.897 | False | 0.829 | 0.067 |
| t | gemma3-12b | gemma3-12b-q4 | 0.481 | 0.838 | 0.061 | 0.926 | False | 0.835 | 0.057 |
| t | gemma3-12b | gemma3-12b-qat | 0.397 | 0.718 | 0.090 | 0.841 | False | 0.714 | 0.090 |
| t | gemma3-12b | gemma3-4b-bf16 | 0.437 | 0.928 | 0.101 | 0.967 | False | 0.928 | 0.103 |
| t | gemma3-12b | gemma3-12b-k2 | 0.361 | 0.833 | 0.062 | 0.900 | False | 0.836 | 0.059 |
| t | gemma3-12b | qwen3-8b-bf16 | 0.203 | 0.905 | 0.050 | 0.944 | False | 0.902 | 0.049 |
| t | gemma3-12b | llama31-8b-bf16 | 0.249 | 0.767 | 0.130 | 0.905 | False | 0.769 | 0.130 |
| t | llama31-8b | llama31-8b-bf16 | 0.249 | 0.767 | 0.200 | 0.905 | False | 0.769 | 0.200 |
| t | llama31-8b | llama31-8b-q8 | 0.254 | 0.796 | 0.173 | 0.877 | False | 0.796 | 0.175 |
| t | llama31-8b | llama31-8b-q4 | 0.251 | 0.794 | 0.187 | 0.883 | False | 0.797 | 0.188 |
| t | llama31-8b | llama32-3b-bf16 | 0.322 | 0.732 | 0.457 | 0.899 | False | 0.736 | 0.460 |
| t | llama31-8b | llama31-8b-k2 | 0.308 | 0.811 | 0.192 | 0.908 | False | 0.812 | 0.192 |
| t | llama31-8b | qwen3-8b-bf16 | 0.203 | 0.905 | 0.072 | 0.944 | False | 0.904 | 0.070 |
| t | llama31-8b | gemma3-12b-bf16 | 0.408 | 0.831 | 0.070 | 0.898 | False | 0.832 | 0.067 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.115 | 0.854 | 0.064 | 0.904 | False | 0.852 | 0.064 |
| t | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.089 | 0.841 | 0.041 | 0.912 | False | 0.841 | 0.043 |
| t | qwen3-30b-a3b | qwen3-8b-bf16 | 0.203 | 0.905 | 0.146 | 0.944 | False | 0.904 | 0.139 |
| t0 | qwen3-8b | qwen3-8b-bf16 | 0.185 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q8 | 0.192 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-q4 | 0.160 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-4b-bf16 | 0.198 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-8b-k2 | 0.278 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | gemma3-12b-bf16 | 0.405 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | llama31-8b-bf16 | 0.256 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-8b | qwen3-30b-a3b-q8 | 0.123 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-bf16 | 0.405 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q8 | 0.403 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-q4 | 0.461 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-qat | 0.413 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-4b-bf16 | 0.423 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | gemma3-12b-k2 | 0.396 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | qwen3-8b-bf16 | 0.185 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | gemma3-12b | llama31-8b-bf16 | 0.256 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-bf16 | 0.256 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q8 | 0.240 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-q4 | 0.235 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama32-3b-bf16 | 0.305 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | llama31-8b-k2 | 0.313 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | qwen3-8b-bf16 | 0.185 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | llama31-8b | gemma3-12b-bf16 | 0.405 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q8 | 0.123 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-30b-a3b-q4 | 0.102 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |
| t0 | qwen3-30b-a3b | qwen3-8b-bf16 | 0.185 | 1.000 | 0.000 | 1.000 | True | 1.000 | 0.000 |

## Release sequences: probability of any false block on A/A releases

| mode | gate | policy | fwer | fwer_low | fwer_high | n_sequences | aa_block_rate | aa_low | aa_high | n_aa_steps | power_on_worse_steps | mean_cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G2_fresh_replay | replay | 0.176 | 0.151 | 0.204 | 796 | 0.032 | 0.027 | 0.037 | 4773 | 0.187 | 421.804 |
| t | G2_fresh_replay | replay_fixed | 0.107 | 0.087 | 0.130 | 796 | 0.019 | 0.015 | 0.023 | 4773 | 0.613 | 315.401 |
| t | G3L_per_language | - | 0.413 | 0.380 | 0.448 | 796 | 0.089 | 0.081 | 0.097 | 4773 | 0.958 | 4000.000 |
| t | G3_representative | - | 0.201 | 0.175 | 0.230 | 796 | 0.037 | 0.032 | 0.043 | 4773 | 0.870 | 4000.000 |
| t | G4_stratified | - | 0.008 | 0.003 | 0.016 | 796 | 0.001 | 0.001 | 0.003 | 4773 | 0.803 | 4154.641 |
| t | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 796 | 0.000 | 0.000 | 0.001 | 4773 | 0.723 | 3113.812 |
| t | G4_stratified_fixed_alpha | - | 0.101 | 0.081 | 0.123 | 796 | 0.018 | 0.014 | 0.022 | 4773 | 0.916 | 4126.362 |
| t0 | G2_fresh_replay | replay | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.203 | 406.400 |
| t0 | G2_fresh_replay | replay_fixed | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.744 | 252.912 |
| t0 | G3L_per_language | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.987 | 4000.000 |
| t0 | G3_representative | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.961 | 4000.000 |
| t0 | G4_stratified | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.859 | 4131.953 |
| t0 | G4_stratified_anytime | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.765 | 3136.325 |
| t0 | G4_stratified_fixed_alpha | - | 0.000 | 0.000 | 0.005 | 799 | 0.000 | 0.000 | 0.001 | 4763 | 0.975 | 4109.328 |

## Replay suite size

| mode | policy | size | mean_actual_size | est_sd_within_pair | mean_abs_gap_est_vs_pop | disagreement_population | pass_rate_when_worse_overall_but_better_on_suite | n_pairs |
|---|---|---|---|---|---|---|---|---|
| t | replay | 50 | 50.000 | 0.070 | 0.224 | 0.598 | 1.000 | 18 |
| t | replay | 100 | 99.558 | 0.046 | 0.217 | 0.600 | 1.000 | 18 |
| t | replay | 200 | 160.557 | 0.035 | 0.218 | 0.593 | 0.994 | 18 |
| t | replay | 400 | 162.258 | 0.036 | 0.216 | 0.593 | 0.992 | 18 |
| t | replay | 800 | 179.939 | 0.033 | 0.211 | 0.597 | 0.994 | 18 |
| t | replay | 1600 | 212.983 | 0.030 | 0.204 | 0.597 | 0.994 | 18 |
| t | replay_fixed | 50 | 49.972 | 0.076 | 0.241 | 0.472 | 1.000 | 18 |
| t | replay_fixed | 100 | 85.723 | 0.064 | 0.237 | 0.472 | 0.978 | 18 |
| t | replay_fixed | 200 | 116.115 | 0.058 | 0.235 | 0.444 | 1.000 | 18 |
| t | replay_fixed | 400 | 117.049 | 0.057 | 0.236 | 0.432 | 1.000 | 18 |
| t | replay_fixed | 800 | 125.923 | 0.054 | 0.233 | 0.450 | 1.000 | 18 |
| t | replay_fixed | 1600 | 146.892 | 0.050 | 0.235 | 0.469 | 1.000 | 18 |
| t0 | replay | 50 | 50.000 | 0.053 | 0.329 | 0.500 | 1.000 | 18 |
| t0 | replay | 100 | 99.272 | 0.032 | 0.326 | 0.500 | 1.000 | 18 |
| t0 | replay | 200 | 151.258 | 0.022 | 0.326 | 0.500 | 1.000 | 18 |
| t0 | replay | 400 | 151.691 | 0.023 | 0.326 | 0.500 | 1.000 | 18 |
| t0 | replay | 800 | 167.483 | 0.020 | 0.324 | 0.500 | 1.000 | 18 |
| t0 | replay | 1600 | 193.674 | 0.016 | 0.317 | 0.500 | 1.000 | 18 |
| t0 | replay_fixed | 50 | 49.882 | 0.052 | 0.344 | 0.396 |  | 18 |
| t0 | replay_fixed | 100 | 79.795 | 0.044 | 0.341 | 0.405 |  | 18 |
| t0 | replay_fixed | 200 | 98.848 | 0.042 | 0.342 | 0.400 |  | 18 |
| t0 | replay_fixed | 400 | 99.530 | 0.041 | 0.341 | 0.400 |  | 18 |
| t0 | replay_fixed | 800 | 106.019 | 0.039 | 0.342 | 0.400 |  | 18 |
| t0 | replay_fixed | 1600 | 120.686 | 0.034 | 0.342 | 0.400 |  | 18 |

## English traffic share vs language-blind misses

| mode | en_share | gate | language | rate | ci_low | ci_high | n_pairs | n_replicates | replay_en_fraction |
|---|---|---|---|---|---|---|---|---|---|
| t | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.242 |
| t | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.242 |
| t | 0.500 | G2_fresh_replay | sw | 0.980 | 0.945 | 1.000 | 10 | 720 | 0.242 |
| t | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.242 |
| t | 0.500 | G4_stratified_fixed_alpha | es | 0.029 | 0.000 | 0.087 | 8 | 540 | 0.242 |
| t | 0.500 | G4_stratified_fixed_alpha | hi | 0.094 | 0.000 | 0.283 | 9 | 660 | 0.242 |
| t | 0.500 | G4_stratified_fixed_alpha | sw | 0.185 | 0.023 | 0.405 | 10 | 720 | 0.242 |
| t | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.242 |
| t | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.267 |
| t | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 9 | 660 | 0.267 |
| t | 0.700 | G2_fresh_replay | sw | 0.988 | 0.965 | 1.000 | 10 | 720 | 0.267 |
| t | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.267 |
| t | 0.700 | G4_stratified_fixed_alpha | es | 0.044 | 0.000 | 0.131 | 8 | 540 | 0.267 |
| t | 0.700 | G4_stratified_fixed_alpha | hi | 0.094 | 0.000 | 0.283 | 9 | 660 | 0.267 |
| t | 0.700 | G4_stratified_fixed_alpha | sw | 0.208 | 0.035 | 0.448 | 10 | 720 | 0.267 |
| t | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.267 |
| t | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.390 |
| t | 0.900 | G2_fresh_replay | hi | 0.998 | 0.994 | 1.000 | 9 | 660 | 0.390 |
| t | 0.900 | G2_fresh_replay | sw | 0.992 | 0.977 | 1.000 | 10 | 720 | 0.390 |
| t | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.390 |
| t | 0.900 | G4_stratified_fixed_alpha | es | 0.062 | 0.000 | 0.188 | 8 | 540 | 0.390 |
| t | 0.900 | G4_stratified_fixed_alpha | hi | 0.106 | 0.000 | 0.309 | 9 | 660 | 0.390 |
| t | 0.900 | G4_stratified_fixed_alpha | sw | 0.212 | 0.050 | 0.437 | 10 | 720 | 0.390 |
| t | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.390 |
| t | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.611 |
| t | 0.970 | G2_fresh_replay | hi | 0.998 | 0.994 | 1.000 | 9 | 660 | 0.611 |
| t | 0.970 | G2_fresh_replay | sw | 0.997 | 0.990 | 1.000 | 10 | 720 | 0.611 |
| t | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.611 |
| t | 0.970 | G4_stratified_fixed_alpha | es | 0.098 | 0.000 | 0.294 | 8 | 540 | 0.611 |
| t | 0.970 | G4_stratified_fixed_alpha | hi | 0.107 | 0.000 | 0.314 | 9 | 660 | 0.611 |
| t | 0.970 | G4_stratified_fixed_alpha | sw | 0.259 | 0.078 | 0.517 | 10 | 720 | 0.611 |
| t | 0.970 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.611 |
| t0 | 0.500 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.264 |
| t0 | 0.500 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.264 |
| t0 | 0.500 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.264 |
| t0 | 0.500 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.264 |
| t0 | 0.500 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.264 |
| t0 | 0.500 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.264 |
| t0 | 0.500 | G4_stratified_fixed_alpha | sw | 0.092 | 0.000 | 0.275 | 8 | 600 | 0.264 |
| t0 | 0.500 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.264 |
| t0 | 0.700 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.284 |
| t0 | 0.700 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.284 |
| t0 | 0.700 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.284 |
| t0 | 0.700 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.284 |
| t0 | 0.700 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.284 |
| t0 | 0.700 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.284 |
| t0 | 0.700 | G4_stratified_fixed_alpha | sw | 0.094 | 0.000 | 0.281 | 8 | 600 | 0.284 |
| t0 | 0.700 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.284 |
| t0 | 0.900 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.396 |
| t0 | 0.900 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.396 |
| t0 | 0.900 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.396 |
| t0 | 0.900 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.396 |
| t0 | 0.900 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.396 |
| t0 | 0.900 | G4_stratified_fixed_alpha | hi | 0.000 | 0.000 | 0.000 | 8 | 600 | 0.396 |
| t0 | 0.900 | G4_stratified_fixed_alpha | sw | 0.102 | 0.000 | 0.306 | 8 | 600 | 0.396 |
| t0 | 0.900 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.396 |
| t0 | 0.970 | G2_fresh_replay | es | 1.000 | 1.000 | 1.000 | 8 | 540 | 0.610 |
| t0 | 0.970 | G2_fresh_replay | hi | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.610 |
| t0 | 0.970 | G2_fresh_replay | sw | 1.000 | 1.000 | 1.000 | 8 | 600 | 0.610 |
| t0 | 0.970 | G2_fresh_replay | zh | 1.000 | 1.000 | 1.000 | 7 | 540 | 0.610 |
| t0 | 0.970 | G4_stratified_fixed_alpha | es | 0.000 | 0.000 | 0.000 | 8 | 540 | 0.610 |
| t0 | 0.970 | G4_stratified_fixed_alpha | hi | 0.007 | 0.000 | 0.021 | 8 | 600 | 0.610 |
| t0 | 0.970 | G4_stratified_fixed_alpha | sw | 0.106 | 0.000 | 0.319 | 8 | 600 | 0.610 |
| t0 | 0.970 | G4_stratified_fixed_alpha | zh | 0.000 | 0.000 | 0.000 | 7 | 540 | 0.610 |

## Cost of language coverage (G4 budget x per-language floor)

| mode | gate | budget | floor | language | rate | ci_low | ci_high | n_pairs | n_replicates | aa_block_rate | aa_low | aa_high | n_aa |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t | G3_representative | 1000 |  | en | 0.022 | 0.000 | 0.050 | 8 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | es | 0.522 | 0.212 | 0.822 | 8 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | hi | 0.485 | 0.185 | 0.778 | 9 | 440 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | sw | 0.709 | 0.464 | 0.922 | 10 | 480 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 1000 |  | zh | 0.391 | 0.143 | 0.659 | 7 | 360 | 0.037 | 0.017 | 0.079 | 160 |
| t | G3_representative | 2000 |  | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | es | 0.494 | 0.188 | 0.806 | 8 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | hi | 0.457 | 0.185 | 0.741 | 9 | 440 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | sw | 0.679 | 0.437 | 0.902 | 10 | 480 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 2000 |  | zh | 0.350 | 0.136 | 0.636 | 7 | 360 | 0.056 | 0.030 | 0.103 | 160 |
| t | G3_representative | 4000 |  | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 4000 |  | es | 0.453 | 0.156 | 0.766 | 8 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 4000 |  | hi | 0.421 | 0.139 | 0.741 | 9 | 440 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 4000 |  | sw | 0.629 | 0.375 | 0.868 | 10 | 480 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 4000 |  | zh | 0.304 | 0.071 | 0.589 | 7 | 360 | 0.044 | 0.021 | 0.088 | 160 |
| t | G3_representative | 8000 |  | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 8000 |  | es | 0.441 | 0.131 | 0.753 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 8000 |  | hi | 0.410 | 0.117 | 0.741 | 9 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 8000 |  | sw | 0.604 | 0.345 | 0.856 | 10 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G3_representative | 8000 |  | zh | 0.289 | 0.071 | 0.575 | 7 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 1000 | 0.050 | en | 0.056 | 0.000 | 0.163 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | es | 0.062 | 0.003 | 0.169 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | hi | 0.149 | 0.006 | 0.374 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | sw | 0.267 | 0.062 | 0.513 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.050 | zh | 0.011 | 0.000 | 0.025 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 1000 | 0.150 | en | 0.075 | 0.000 | 0.213 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | es | 0.041 | 0.000 | 0.122 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | hi | 0.127 | 0.006 | 0.349 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | sw | 0.227 | 0.033 | 0.472 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | en | 0.113 | 0.013 | 0.272 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | es | 0.078 | 0.000 | 0.203 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | hi | 0.137 | 0.014 | 0.348 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | sw | 0.263 | 0.056 | 0.515 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 1000 | 0.250 | zh | 0.020 | 0.000 | 0.055 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | en | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | es | 0.059 | 0.000 | 0.178 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | hi | 0.128 | 0.000 | 0.350 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | sw | 0.253 | 0.048 | 0.505 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.150 | en | 0.019 | 0.000 | 0.056 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | es | 0.059 | 0.000 | 0.178 | 8 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | hi | 0.100 | 0.000 | 0.294 | 9 | 440 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | sw | 0.223 | 0.048 | 0.455 | 10 | 480 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.013 | 0.003 | 0.044 | 160 |
| t | G4_stratified | 2000 | 0.250 | en | 0.041 | 0.000 | 0.122 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | es | 0.056 | 0.000 | 0.169 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | hi | 0.094 | 0.000 | 0.283 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | sw | 0.205 | 0.045 | 0.420 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | es | 0.053 | 0.000 | 0.159 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | hi | 0.102 | 0.000 | 0.302 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | sw | 0.219 | 0.042 | 0.447 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | es | 0.034 | 0.000 | 0.103 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | hi | 0.106 | 0.000 | 0.317 | 9 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | sw | 0.173 | 0.028 | 0.365 | 10 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | es | 0.025 | 0.000 | 0.075 | 8 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | hi | 0.081 | 0.000 | 0.242 | 9 | 440 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | sw | 0.155 | 0.020 | 0.330 | 10 | 480 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.006 | 0.001 | 0.035 | 160 |
| t | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.050 | es | 0.041 | 0.000 | 0.122 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.050 | hi | 0.097 | 0.000 | 0.292 | 9 | 440 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.050 | sw | 0.182 | 0.033 | 0.385 | 10 | 480 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.150 | es | 0.013 | 0.000 | 0.038 | 8 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.150 | hi | 0.064 | 0.000 | 0.192 | 9 | 440 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.150 | sw | 0.100 | 0.010 | 0.218 | 10 | 480 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.025 | 0.010 | 0.063 | 160 |
| t | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | hi | 0.039 | 0.000 | 0.117 | 9 | 440 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | sw | 0.070 | 0.000 | 0.175 | 10 | 480 | 0.019 | 0.006 | 0.054 | 160 |
| t | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.019 | 0.006 | 0.054 | 160 |
| t0 | G3_representative | 1000 |  | en | 0.091 | 0.000 | 0.266 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | es | 0.416 | 0.128 | 0.719 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | hi | 0.436 | 0.128 | 0.744 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | sw | 0.559 | 0.306 | 0.800 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 1000 |  | zh | 0.400 | 0.139 | 0.682 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | en | 0.075 | 0.000 | 0.225 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | es | 0.384 | 0.122 | 0.678 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | hi | 0.405 | 0.122 | 0.697 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | sw | 0.522 | 0.272 | 0.756 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 2000 |  | zh | 0.368 | 0.139 | 0.632 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | en | 0.056 | 0.000 | 0.169 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | es | 0.375 | 0.125 | 0.688 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | hi | 0.396 | 0.125 | 0.688 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | sw | 0.494 | 0.244 | 0.744 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 4000 |  | zh | 0.357 | 0.143 | 0.643 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | en | 0.009 | 0.000 | 0.028 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | es | 0.341 | 0.084 | 0.625 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | hi | 0.361 | 0.084 | 0.667 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | sw | 0.412 | 0.163 | 0.688 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G3_representative | 8000 |  | zh | 0.318 | 0.096 | 0.604 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | sw | 0.125 | 0.000 | 0.375 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | en | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | es | 0.003 | 0.000 | 0.009 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | hi | 0.003 | 0.000 | 0.009 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | sw | 0.125 | 0.000 | 0.375 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | sw | 0.119 | 0.000 | 0.356 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 1000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | sw | 0.122 | 0.000 | 0.366 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | sw | 0.100 | 0.000 | 0.300 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | sw | 0.100 | 0.000 | 0.300 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 2000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | sw | 0.116 | 0.000 | 0.347 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | sw | 0.075 | 0.000 | 0.225 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | sw | 0.047 | 0.000 | 0.141 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 4000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | sw | 0.081 | 0.000 | 0.244 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.050 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | sw | 0.022 | 0.000 | 0.066 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.150 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | en | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | es | 0.000 | 0.000 | 0.000 | 8 | 360 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | hi | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | sw | 0.000 | 0.000 | 0.000 | 8 | 400 | 0.000 | 0.000 | 0.023 | 160 |
| t0 | G4_stratified | 8000 | 0.250 | zh | 0.000 | 0.000 | 0.000 | 7 | 360 | 0.000 | 0.000 | 0.023 | 160 |

## Language transfer: t_native

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.022 | 0.000 | 0.000 | 0.000 | 0.000 |
| es | 0.004 | 0.002 | 0.002 | 0.006 | 0.000 |
| hi | 0.006 | 0.006 | 0.005 | 0.015 | 0.006 |
| sw | 0.000 | 0.000 | 0.023 | 0.000 | 0.000 |
| zh | 0.000 | 0.002 | 0.005 | 0.008 | 0.002 |

## Language transfer: t_cross_rendered

| source_lang | en | es | hi | sw | zh |
|---|---|---|---|---|---|
| en | 0.011 | 0.244 | 0.423 | 0.219 | 0.244 |
| es | 0.107 | 0.002 | 0.120 | 0.008 | 0.076 |
| hi | 0.335 | 0.324 | 0.006 | 0.106 | 0.176 |
| sw | 0.289 | 0.611 | 0.450 | 0.000 | 0.528 |
| zh | 0.022 | 0.235 | 0.026 | 0.007 | 0.002 |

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
| en | 0.000 | 0.333 | 0.400 | 0.300 | 0.111 |
| es | 0.111 | 0.000 | 0.000 | 0.000 | 0.111 |
| hi | 0.333 | 0.111 | 0.000 | 0.300 | 0.222 |
| sw | 0.333 | 0.556 | 0.400 | 0.000 | 0.444 |
| zh | 0.000 | 0.111 | 0.100 | 0.000 | 0.000 |

## Mechanism transfer: t_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.133 | 0.058 | 0.808 |
| model_swap | 1.000 | 0.000 | 0.100 | 0.825 |
| quantization | 0.739 | 0.233 | 0.011 | 0.375 |
| retriever | 1.000 | 0.306 | 0.067 |  |

## Mechanism transfer: t_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.361 | 0.175 | 0.883 |
| model_swap | 0.992 | 0.200 | 0.171 | 0.958 |
| quantization | 0.978 | 0.339 | 0.172 | 0.917 |
| retriever | 0.983 | 0.361 | 0.171 |  |

## Mechanism transfer: t_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.667 | 0.350 | 0.850 |
| model_swap | 0.992 | 0.450 | 0.350 | 0.800 |
| quantization | 0.033 | 0.000 | 0.017 | 0.025 |
| retriever | 0.975 | 0.333 | 0.104 |  |

## Mechanism transfer: t0_cross_rendered

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.206 | 0.033 | 0.925 |
| model_swap | 0.667 | 0.017 | 0.100 | 0.992 |
| quantization | 0.342 | 0.322 | 0.000 | 0.042 |
| retriever | 0.667 | 0.333 | 0.017 |  |

## Mechanism transfer: t0_random

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 0.422 | 0.750 | 0.992 |
| model_swap | 0.639 | 0.292 | 0.533 | 0.983 |
| quantization | 0.725 | 0.461 | 0.633 | 0.983 |
| retriever | 0.611 | 0.444 | 0.633 |  |

## Mechanism transfer: t0_replay

| source_mech | model_size | model_swap | quantization | retriever |
|---|---|---|---|---|
| model_size |  | 1.000 | 1.000 | 1.000 |
| model_swap | 1.000 | 1.000 | 1.000 | 1.000 |
| quantization | 0.292 | 0.239 | 1.000 | 0.158 |
| retriever | 1.000 | 1.000 | 1.000 |  |
