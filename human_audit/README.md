# Human translation audit

This is the bilingual human audit of the non-English text described in Appendix C. It is prepared but has not
been carried out yet.

An LLM (Reviewer 3 in Appendix C) filled in the same sheets on 2026-12-22. Its answers are in
`data/translation_review/reviewer3/`; they are an LLM review and do not count as this audit.

## Who reviews

- **Per language** (Spanish, Chinese, Hindi, Swahili): two people who are fluent in English and native or
  near-native in the language. Neither may have written or reviewed the translations before.
- **Reviewer 1** reviews every pair.
- **Reviewer 2** reviews a sample: every pair Reviewer 1 flagged, plus a random 25% of the pairs Reviewer 1
  accepted. `second_review.py` draws this sample with a fixed seed (4041).
- **What reviewers do not see:** model outputs, model accuracy, or which languages "do badly". The sheets
  contain none of these.

## What is reviewed

`sheets/audit_<language>.csv` has one row per pair: an English source text and its translation. That is 30 pairs
per language, 120 in all:

- **Templates (18 per language):** the 6 arithmetic problems, the lookup record line, the 2 lookup questions,
  and the instruction and label strings. Each problem shows three instantiated examples.
- **The fix sentence**, on its own and inside a full example prompt.
- **Every instruction sentence added in the sequential-fix experiment**, on its own and inside a full example
  prompt.

## The four checks and one classification

Fill one value per column:

| Column | Values | Question |
|---|---|---|
| `meaning` | SAME / CHANGED | Does the translation ask for exactly the same thing as the English, so that the same number or record is the right answer? |
| `answer_valid` | YES / NO / NA | Is the gold answer correct for the translated text? (NA for instruction and label strings without an answer.) |
| `ambiguity` | NONE / AMBIGUOUS | Could a careful native reader reasonably understand the translation in a way that leads to a different answer? |
| `naturalness` | NATURAL / AWKWARD / UNNATURAL | AWKWARD: understandable, but not how a native speaker would write it. UNNATURAL: hard to follow. |
| `currency` | NONE / LOCALISED_SAME_TASK / LOCALISED_CHANGES_TASK | Is a currency or unit adapted to the locale (for example dollars to rupees)? Does that change the arithmetic or the answer? |

Also fill these columns:

- `proposed_wording`: a corrected translation, whenever a pair is flagged.
- `comment`: optional.
- `reviewer_id`: initials or a code, not a name.
- `date`.

A pair is **flagged** when any of these holds: `meaning` = CHANGED, `answer_valid` = NO, `ambiguity` =
AMBIGUOUS, `naturalness` = UNNATURAL, or `currency` = LOCALISED_CHANGES_TASK. AWKWARD on its own, and currency
localisation that keeps the task, are recorded and reported separately; they are not flags.

## Running the audit

Run every command from the repository root.

1. Send `packets/reviewer_packet_<l>.zip` to Reviewer 1 of language `l`. It holds the sheet as an Excel file,
   with a drop-down list for every check, and these instructions. Expect about one hour per language.
2. Save the returned file as `human_audit/completed/audit_<l>.xlsx`, then run
   `python human_audit/make_packets.py --ingest` to convert it to `completed/audit_<l>.csv`.
3. Run `python human_audit/second_review.py <l>` and `python human_audit/make_packets.py --second <l>`, and send
   the resulting packet to Reviewer 2.
4. Save the returned file as `human_audit/completed/second_<l>.xlsx` and run
   `python human_audit/make_packets.py --ingest` again.
5. Run `python human_audit/ingest.py`. It writes `AUDIT_RESULT.md` and `AUDIT_RESULT.csv`, with one outcome per
   pair:
   - **keep**: no flag;
   - **reword**: flagged by both reviewers, or by the only one if there is no second review;
   - **disputed**: flagged by one reviewer only; the analysis is reported both ways.

## After the audit

A reworded template becomes a new prompt version in `replaygate/tasks/languages.py`, under a new version key;
the old text stays. The affected items are re-rendered, and all their responses are regenerated for every
configuration. Old responses are never edited or re-graded to fit the new text. Results are reported with and
without the reworded templates. A pair whose meaning both reviewers mark CHANGED, with no wording agreed, is
excluded, as in the LLM review.

## Files

| File | Role |
|---|---|
| `make_kit.py` | Builds the sheets from the review packets, the fix sentence and the sequential-fix instructions. |
| `make_packets.py` | Builds the Excel packets, and converts returned Excel files to CSV (`--ingest`). |
| `audit_rules.py` | The allowed values and the flag rule. |
| `second_review.py` | Draws Reviewer 2's sample. |
| `ingest.py` | Validates the entries, combines the reviews, computes agreement and writes the results; `--dir` reads the sheets of another folder. |

## A small check of the grader

`grading/grading_check.xlsx` holds responses in Chinese and Swahili in which the grader and its predecessor read
different answers. All answers are whole numbers. No person has filled it in yet. `python human_audit/grading_check.py score`
compares a filled sheet in `completed/` with the grader, its predecessor and the two language-model judges.
