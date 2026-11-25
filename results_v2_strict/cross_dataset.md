# Headline effects across datasets

| mode | metric | ours | belebele | mgsm | global_mmlu | xquad |
|---|---|---|---|---|---|---|
| t | A/A false blocks: G1 stale, fixed suite | 0.996 | 0.882 | 0.925 | 0.972 | 0.900 |
| t | A/A false blocks: G2 fresh replay | 0.039 | 0.029 | 0.020 | 0.030 | 0.026 |
| t | A/A false blocks: G3L per language (no correction) | 0.145 | 0.097 | 0.106 | 0.120 | 0.099 |
| t | A/A false blocks: G4 stratified | 0.015 | 0.013 | 0.012 | 0.012 | 0.009 |
| t | Power: G2 replay (unfixed) | 0.295 | 0.006 | 0.297 | 0.008 | 0.001 |
| t | Power: G2 replay (fixed) | 0.982 | 0.677 | 0.661 | 0.739 | 0.740 |
| t | Power: G3 representative | 0.929 | 0.813 | 0.849 | 0.863 | 0.900 |
| t | Power: G4 stratified | 0.995 | 0.873 | 0.903 | 0.805 | 0.921 |
| t | Disagreement with population truth: G2 replay | 0.392 | 0.597 | 0.399 | 0.661 | 0.600 |
| t | Disagreement with population truth: G3 | 0.039 | 0.112 | 0.086 | 0.091 | 0.060 |
| t | Disagreement with population truth: G4 | 0.245 | 0.298 | 0.216 | 0.303 | 0.208 |
| t | Language-blind miss (non-English mean): G2 replay | 0.752 | 0.996 | 0.705 | 1.000 | 1.000 |
| t | Language-blind miss (non-English mean): G3 | 0.325 | 0.501 | 0.297 | 0.228 | 0.264 |
| t | Language-blind miss (non-English mean): G4 | 0.085 | 0.090 | 0.144 | 0.057 | 0.082 |
| t | RTM predicted rerun fail rate (replay) | 0.644 | 0.840 | 0.670 | 0.855 | 0.813 |
| t | RTM observed rerun fail rate (replay) | 0.642 | 0.840 | 0.670 | 0.855 | 0.814 |
| t0 | A/A false blocks: G1 stale, fixed suite | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | A/A false blocks: G2 fresh replay | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | A/A false blocks: G3L per language (no correction) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | A/A false blocks: G4 stratified | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | Power: G2 replay (unfixed) | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| t0 | Power: G2 replay (fixed) | 1.000 | 1.000 | 1.000 | 0.989 | 1.000 |
| t0 | Power: G3 representative | 0.864 | 0.864 | 0.940 | 0.937 | 0.985 |
| t0 | Power: G4 stratified | 1.000 | 1.000 | 0.999 | 0.970 | 1.000 |
| t0 | Disagreement with population truth: G2 replay | 0.500 | 0.500 | 0.611 | 0.611 | 0.524 |
| t0 | Disagreement with population truth: G3 | 0.071 | 0.071 | 0.039 | 0.038 | 0.010 |
| t0 | Disagreement with population truth: G4 | 0.459 | 0.354 | 0.229 | 0.352 | 0.357 |
| t0 | Language-blind miss (non-English mean): G2 replay | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| t0 | Language-blind miss (non-English mean): G3 | 0.392 | 0.453 | 0.199 | 0.292 | 0.241 |
| t0 | Language-blind miss (non-English mean): G4 | 0.015 | 0.021 | 0.006 | 0.009 | 0.007 |
| t0 | RTM predicted rerun fail rate (replay) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| t0 | RTM observed rerun fail rate (replay) | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
