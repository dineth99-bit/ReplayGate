| Gate | Decision error, 250 calls | 1,000 calls | 4,000 calls | Harmful shipped | Harmless blocked | Unchanged blocked |
|---|---|---|---|---|---|---|
| replay + check (submitted) | 28.7 | **19.9** | **14.4** | 25.3 | 3.6 | 3.6 |
| stratified | 32.2 | 23.4 | 18.9 | 30.5 | 7.4 | 2.9 |
| language+recurrence | 32.1 | 23.4 | 19.6 | 29.8 | 9.4 | 3.2 |
| per-language | 39.7 | 27.3 | 20.2 | 39.1 | 1.2 | 3.9 |
| balanced | 33.5 | 22.8 | 20.5 | 39.9 | 1.0 | 3.8 |
| replay x3 | 27.0 | 25.5 | 25.2 | 28.9 | 21.5 | 4.8 |
| replay | **26.9** | 26.2 | 26.5 | 36.3 | 16.6 | 2.6 |
| representative | 35.0 | 29.5 | 27.0 | 53.8 | 0.2 | 4.5 |
| always-ship | 50.0 | 50.0 | 50.0 | 100.0 | 0.0 | 0.0 |
| language-drop (not valid) | 32.2 | 26.2 | 20.5 | 3.9 | 37.1 | 57.2 |
| sample-drop (not valid) | 26.2 | 22.4 | 20.9 | 36.6 | 5.2 | 21.1 |
| recorded-test (not valid) | 48.4 | 48.3 | 48.3 | 0.0 | 96.6 | 86.2 |
| recorded-drop (not valid) | 50.0 | 50.0 | 50.0 | 0.0 | 100.0 | 99.2 |
| all-pass (not valid) | 50.0 | 50.0 | 50.0 | 0.0 | 100.0 | 99.3 |
