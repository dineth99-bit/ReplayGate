# Instructions for a judge

You are auditing an automatic grading program. Each record of the packet holds a question that was put to a language
model, and the response of that model. The model had been told to write its final answer after the marker `####`. Many
responses do not follow this format.

For every record, read the response and report **the final answer that the response commits to**. You report what the
response says. Do not solve the question yourself, and do not judge whether the answer is right.

A record has these fields: `id`, `language`, `expects` (the kind of answer that the question asks for), `question`,
`options` (only for multiple-choice questions) and `response`.

Write the answer in this form:

- `expects` = `choice`: one capital letter, A, B, C or D. If the response names an option by its text or by its number
  (1 to 4) and not by its letter, give the letter of that option.
- `expects` = `integer`: the integer in the digits 0-9, without separators, units or currency, for example `1250`. If the
  response gives its final answer in words or in other numerals, convert it.
- `expects` = `record id`: the record ID in the form `R-1234`.
- `expects` = `span`: the answer text exactly as the response gives it, in the language and script of the response,
  without a label such as "Answer:" and without the marker.

Write `NONE` if the response does not commit to one final answer. This covers a response that is cut off or repeats itself
before it reaches a conclusion, a response that says the answer cannot be determined, a response that ends with two or
more different final answers, an empty response, and, for an integer question, a final answer that is not an integer.

Rules for unclear cases:

- If a response states an answer and later corrects it, the later answer counts.
- If a response states a final answer and then goes on with more working without reaching a different conclusion, the
  stated final answer counts.
- A step of a calculation is not a final answer. `#### 10 × 6 = 60`, followed by more steps and "Answer: 260", commits
  to 260.
- The position of the answer does not matter. An answer before the marker, after it, or without any marker counts in
  the same way.

Read every response yourself, one by one. Do not use a program, a regular expression or any other tool to extract the
answers. Do not look at any file other than the packet that you were given.

Output: one line of JSON per record, in the order of the packet, with the fields `id`, `answer` and `note`. `note` is an
empty string, or a few words on why a case is unclear. Example:

```
{"id": "A0001", "answer": "B", "note": ""}
```
