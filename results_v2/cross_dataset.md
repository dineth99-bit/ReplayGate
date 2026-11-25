# Headline effects across datasets

| mode | metric | ours | belebele | mgsm | global_mmlu | xquad |
|---|---|---|---|---|---|---|
| t | A/A false blocks: G1 stale, fixed suite | 0.989 | 0.665 | 0.925 | 0.943 | 0.836 |
| t | A/A false blocks: G2 fresh replay | 0.037 | 0.015 | 0.026 | 0.021 | 0.024 |
| t | A/A false blocks: G3L per language (no correction) | 0.129 | 0.083 | 0.111 | 0.102 | 0.100 |
| t | A/A false blocks: G4 stratified | 0.013 | 0.009 | 0.013 | 0.013 | 0.015 |
| t | Power: G2 replay (unfixed) | 0.249 | 0.003 | 0.306 | 0.008 | 0.000 |
| t | Power: G2 replay (fixed) | 0.922 | 0.876 | 0.676 | 0.805 | 0.679 |
| t | Power: G3 representative | 0.913 | 0.924 | 0.720 | 0.717 | 0.902 |
| t | Power: G4 stratified | 0.997 | 0.931 | 0.854 | 0.792 | 0.891 |
| t | Disagreement with population truth: G2 replay | 0.417 | 0.573 | 0.421 | 0.606 | 0.600 |
| t | Disagreement with population truth: G3 | 0.049 | 0.050 | 0.209 | 0.177 | 0.059 |
| t | Disagreement with population truth: G4 | 0.184 | 0.088 | 0.294 | 0.278 | 0.205 |
| t | Language-blind miss (non-English mean): G2 replay | 0.780 | 0.997 | 0.652 | 1.000 | 1.000 |
| t | Language-blind miss (non-English mean): G3 | 0.301 | 0.083 | 0.230 | 0.365 | 0.304 |
| t | Language-blind miss (non-English mean): G4 | 0.095 | 0.061 | 0.081 | 0.143 | 0.133 |
| t | RTM predicted rerun fail rate (replay) | 0.635 | 0.873 | 0.647 | 0.869 | 0.817 |
| t | RTM observed rerun fail rate (replay) | 0.634 | 0.873 | 0.645 | 0.869 | 0.817 |
| t0 | A/A false blocks: G1 stale, fixed suite | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | A/A false blocks: G2 fresh replay | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | A/A false blocks: G3L per language (no correction) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | A/A false blocks: G4 stratified | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | Power: G2 replay (unfixed) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | Power: G2 replay (fixed) | 1.000 | 1.000 | 0.999 | 0.982 | 1.000 |
| t0 | Power: G3 representative | 0.884 | 0.962 | 0.962 | 0.953 | 0.953 |
| t0 | Power: G4 stratified | 1.000 | 0.997 | 0.999 | 0.970 | 0.997 |
| t0 | Disagreement with population truth: G2 replay | 0.474 | 0.571 | 0.667 | 0.579 | 0.524 |
| t0 | Disagreement with population truth: G3 | 0.055 | 0.022 | 0.026 | 0.027 | 0.027 |
| t0 | Disagreement with population truth: G4 | 0.467 | 0.255 | 0.224 | 0.336 | 0.362 |
| t0 | Language-blind miss (non-English mean): G2 replay | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| t0 | Language-blind miss (non-English mean): G3 | 0.395 | 0.036 | 0.181 | 0.248 | 0.271 |
| t0 | Language-blind miss (non-English mean): G4 | 0.000 | 0.002 | 0.000 | 0.009 | 0.008 |
| t0 | RTM predicted rerun fail rate (replay) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| t0 | RTM observed rerun fail rate (replay) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
