# Protocol of the third grading audit

Fixed on 28 December 2026, before the sample was drawn and before any judge saw a response. `FROZEN.sha256` holds the
checksums of this file, of the instructions, of the sample, of the packets and of the grader at that moment. Later changes
are listed under "Deviations" at the end.

## Why a third audit

The second audit (`../v2/`) found that 2.2% of the grades of parser v2.2 change under two judges. This is an average over
the complete bank. A reader of release 1.0.0 pointed out that the errors are not spread evenly: after 4-bit quantization
two models often write the marker and a first guess, work the problem out afterwards and arrive at another answer. Parser
v2.2 graded the guess. In a few pairs of version and language this accounts for a large part of the measured harm.

Parser v3.0 reads the last answer that a response states (`replaygate/answers.py`). It was developed with the 1,000
responses of the second audit and with a packet of 140 unclear responses that the same two judges read
(`development/`). Agreement on these responses says little about new ones. This audit measures the new parser on responses
that played no part in its development.

## Questions

1. How often does parser v3.0 read a response differently from a careful reader, and how often does this change the grade?
2. In the four comparisons in which the correction changes the harm most: does the harm measured with parser v3.0 agree
   with the harm that the judges see?

## Sample

1,000 responses that are neither in the sample of the second audit nor in the development packet.

**Part "bank" (520 responses), for question 1.** The population is the complete bank. A response belongs to the first layer
that applies:

1. `revised`: parser v3.0 reads another answer than parser v2.2;
2. `continued`: at least 20 characters follow the line of the marked answer;
3. `long-unmarked`: no answer marker and at least 150 characters;
4. `fail`: the grade is "wrong";
5. `pass`: the grade is "right".

The layers get 140, 80, 100, 100 and 100 responses. Within a layer every dataset gets 5 responses, or all it has, and the
rest is divided in proportion to the size (largest remainders). Every response has the weight N/n of its stratum (layer and
dataset), so all rates are estimates for the complete bank.

**Part "harm" (480 responses), for question 2.** Four comparisons of a 16-bit model with its 4-bit version: Llama-3.1-8B in
Chinese and Qwen3-8B in Swahili, each on MGSM-Rev2 and on our dataset. For each of the eight cells (dataset, language,
version) 60 responses are drawn at random from the sampled runs (temperature 0.7) of the items that the benchmark uses.

Random draws use the seed 2028. The 1,000 responses are shuffled and numbered B0001 to B1000.

## Blinding, judges and measures

As in the second audit: a judge sees the language, the kind of answer, the question, the options and the response, and
nothing else. The same two judges (`judge_a`, `judge_b`, two models of one provider) read all responses with the same
instructions (`PROMPT.md`), one fresh context per packet of 125. No person takes part. A judgment is not edited after it is
delivered. The measures of question 1 are those of the second protocol, with Wilson intervals at Kish's effective size.

For question 2 the harm is estimated for each comparison as the difference of the failure rates over all responses of the
two cells under the grades of the parser, plus the mean difference between the grades of the judges and of the parser in
the sample of the 4-bit cell, minus the same in the 16-bit cell. A grade of the judges counts where both agree on
pass or fail; where they differ, it counts one half. The interval is the normal interval of this correction; the
failure rates over all responses are treated as known. The same is computed with the grades of parser v2.2.

## What follows from the results

The results are reported as they are. The parser is not changed after this audit.

## Deviations

None at the time of freezing. Later:

- **The judges are not the two of the second audit.** The plan says "the same two judges", for the development packet and for
  this audit. That is a mistake in the plan. `judge_a` is here the model that was `judge_b` in the second audit, and `judge_b`
  is a third model of the same provider. Both followed the same instructions, each packet in a fresh context. The names
  `judge_a` and `judge_b` therefore stand for different models in the folders `v2/` and `v3/`.
- **One comparison was added after the results were known.** `parsers.csv` gives the share of changed grades for parser v2.2 on the same 520 responses, next
  to that of parser v3.0. The plan had only the rate of v3.0. The definition of a changed grade is the one of the plan.
- **A judge of another provider was added after the results were known.** `judge_c` read all 1,000 responses on 28 December
  2026, with the same instructions and packets. It was started by hand in an interface of its provider and not by the setup of
  the other two judges, so it is not documented that every packet had a fresh context. Its judgments are in `later_judges/`
  and are scored apart (`later_judges.csv`, `later_judges_harm.csv`). The main results stay those of the two planned judges:
  asking for the agreement of three judges instead of two can only lower the rate of changed grades.
- **A second interval for question 2 was added after the results were known.** The normal interval of the plan has no width when
  the judges change no sampled grade, as for Llama-3.1-8B in Chinese on MGSM-Rev2. `harm.csv` keeps it, and next to it gives an
  interval from the Wilson intervals of the four rates of changed grades behind each correction (to a fail and to a pass, with 4
  and with 16 bits), combined by Newcombe's method. The paper reports the second one, which is wider wherever few grades change.
- Nothing else changed: no judgment, no weight and no line of the parser.
