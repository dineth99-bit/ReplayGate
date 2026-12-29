| Gate | Decision error, 250 calls | 1,000 calls | 4,000 calls | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked |
|---|---|---|---|---|---|---|---|
| fixed questions (submitted) | 43.5 | 23.9 | **11.6** | 1.6 | 21.9 | 1.4 | 3.5 |
| replay + check (submitted) | 27.3 | **18.6** | 13.2 | 1.5 | 22.1 | 4.3 | 3.4 |
| stratified | 31.4 | 22.5 | 17.7 | 2.5 | 27.3 | 8.1 | 3.0 |
| language+recurrence | 31.3 | 22.8 | 17.9 | 2.5 | 26.1 | 9.8 | 3.6 |
| per-language | 39.8 | 27.0 | 19.1 | 5.1 | 36.1 | 2.0 | 4.0 |
| balanced | 33.3 | 22.0 | 19.5 | 7.5 | 37.9 | 1.1 | 3.7 |
| early stopping (submitted) | 41.6 | 26.5 | 22.1 | 8.5 | 43.6 | 0.6 | 0.9 |
| replay x3 | **25.2** | 23.6 | 23.5 | 7.6 | 26.6 | 20.4 | 4.7 |
| replay | 25.3 | 24.7 | 25.0 | 10.8 | 33.8 | 16.2 | 2.3 |
| representative | 34.1 | 28.4 | 26.0 | 15.8 | 51.7 | 0.3 | 4.6 |
| always-ship | 50.0 | 50.0 | 50.0 | 50.0 | 100.0 | 0.0 | 0.0 |
| sample-drop (not valid) | 25.7 | 22.1 | 20.8 | 12.7 | 34.7 | 6.9 | 20.8 |
| language-drop (not valid) | 33.2 | 27.9 | 21.9 | 19.7 | 3.0 | 40.7 | 56.4 |
| recorded-test (not valid) | 47.6 | 47.6 | 47.5 | 48.8 | 0.0 | 95.0 | 83.9 |
| recorded-drop (not valid) | 50.0 | 50.0 | 50.0 | 50.0 | 0.0 | 100.0 | 99.2 |
| all-pass (not valid) | 50.0 | 50.0 | 50.0 | 50.0 | 0.0 | 100.0 | 99.3 |
