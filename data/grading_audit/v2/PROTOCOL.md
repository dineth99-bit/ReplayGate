# Protocol of the second grading audit

Fixed on 26 December 2026, before the sample was drawn and before any judge saw a response. `FROZEN.sha256` holds the
checksums of this file, of the instructions, of the sample and of the packets at that moment. Later changes are listed
under "Deviations" at the end.

## Question

Every outcome in the bank comes from a program (`replaygate/answers.py`) that reads the final answer of a response and
compares it with the key. How often does the program read a response differently from a careful reader, and how often
does this change the grade?

The first audit (`../GRADING_AUDIT.csv`, 480 responses) covered the first 371,600 responses of the bank, and its reader
knew the key. This audit covers the complete bank, and its readers are blind.

## Population and sample

- **Population.** All 944,450 responses in the five raw response databases (`bank_ours`, `bank_belebele`, `bank_mgsm`,
  `bank_global_mmlu`, `bank_xquad`), including the responses to the 333 items that the benchmark does not use.
- **Check of the stored grades.** Before sampling, the released grader grades every response again. The number of
  stored readings or grades that it does not reproduce is reported (`population.json`).
- **Strata.** Dataset × language × layer. A response belongs to the first layer that applies:
  1. `sensitive`: the primary grade and the grade of the strict parser differ;
  2. `long-unmarked`: the response has no answer marker and at least 150 characters;
  3. `fail`: the primary grade is "wrong";
  4. `pass`: the primary grade is "right".
  The first two layers are the ones in which the first audit found most wrong readings.
- **Size.** 1,000 responses. Every stratum gets 5 responses, or all it has. The rest is divided in proportion to the
  remaining size of the strata (largest remainders). Within a stratum, responses are drawn at random without replacement
  (seed 2027).
- **Order.** The sampled responses are shuffled and numbered A0001 to A1000, so the number says nothing about the stratum.

## Blinding

A judge receives a packet with, for every response: the number, the language, the kind of answer that the question asks
for, the question, the options of a multiple-choice question, and the response. A judge does not receive the key, the
passage or the records that the question refers to, the dataset, the model, the configuration, the run, the reading of
the program, or any grade. A judge starts from an empty context and has no access to other files of the project.

## Judges

- A judge is a language model that follows `PROMPT.md`, with no further instruction than the place of its packet and
  of its output file.
- At least two judges read every response. The first two (`judge_a`, `judge_b`) are two different models of one
  provider, because no other provider could be reached from the place where the audit ran. They are a first step, not
  three independent providers.
- The packets are part of the release (`packets/`), so judges of other providers can be added. Their output goes to
  `judgments/<name>/`, and `grading_audit.py analyze` then includes them.
- A judgment is not edited after it is delivered. If a file breaks the output format, the judge is asked to deliver the
  packet again, and this is noted under "Deviations".
- No person takes part. This audit does not replace a check by human readers.

## Measures

For every judge and response, the answer of the judge is brought into the form in which the grader compares answers.

- **Wrong reading:** the program and the judge do not give the same final answer. "No final answer" is an answer. Two
  text spans count as the same if one contains the other after the normalisation of the grader.
- **Grade under the judge:** the answer of the judge, compared with the key by the comparison rule of the grader.
- **Changed grade:** the grade under the judge differs from the grade of the program. *False pass*: the program says
  right and the judge's reading is wrong. *False fail*: the reverse.
- **Agreement of judges:** all judges give the same final answer.
- **Confirmed:** a wrong reading or a changed grade on which all judges agree with each other. These are the main
  results, because a single judge can misread a response too.

## Estimates

- Every sampled response has the weight N/n of its stratum (N responses in the bank, n in the sample). All rates are
  weighted shares, so they estimate rates over the complete bank.
- Intervals: Wilson score intervals at 95%, with Kish's effective sample size for the weights.
- Reported for the complete bank and separately by language, dataset, layer and kind of answer; for every judge and
  for the confirmed cases; with Cohen's kappa between the grades of the judges, and between each judge and the program.

## What the audit does not change

The program remains the only grader. No grade in the bank is changed after the audit, whatever it finds. The audit
reports how reliable the grades are. All responses on which a judge and the program differ are listed in
`disagreements.csv`.

## Deviations

None at the time of freezing. Later, on 26 December 2026:

1. **Judges.** `judge_a` and `judge_b` each read all 1,000 responses, in eight packets of 125, one fresh context per
   packet. Every file kept the output format, so no packet was delivered twice. No judgment was edited.
2. **Analysis script.** The first run of `grading_audit.py analyze` stopped with an error on responses for which the
   program had found no answer. The handling of missing readings was corrected before any result was seen. The
   definitions of the measures did not change.
3. **Kappa.** The first results used Cohen's kappa without the weights of the sample. It now uses the weights, like
   every rate, so that it describes the complete bank. Without weights the values were 0.979 between the judges and
   0.905 and 0.889 between the program and each judge.
4. **Two additions after the results were seen.** Both are descriptive and outside the plan above: a breakdown by
   model family (`summary.csv`, `by = family`), and `posthoc_categories.csv`, which sorts the 40 confirmed changed
   grades of the sample into five kinds. The kinds were assigned after the results were known, by a language model
   with the key and the program's reading in view, and no person reviewed them. They explain the disagreements; they
   are not a blind measurement.

`FROZEN.sha256` lists this file as it was before the judges ran, when this section held one line: "None at the time
of freezing." The plan above the heading has not changed since. To check this, put that line back in place of this
section and compare the checksum; `tests/test_audit_and_leaderboard.py` does so.
