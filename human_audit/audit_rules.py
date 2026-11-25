"""Allowed answers and the flag rule, shared by the audit scripts."""
FIELDS = ["meaning", "answer_valid", "ambiguity", "naturalness", "currency", "proposed_wording", "comment",
          "reviewer_id", "date"]
ALLOWED = {"meaning": {"SAME", "CHANGED"}, "answer_valid": {"YES", "NO", "NA"}, "ambiguity": {"NONE", "AMBIGUOUS"},
           "naturalness": {"NATURAL", "AWKWARD", "UNNATURAL"},
           "currency": {"NONE", "LOCALISED_SAME_TASK", "LOCALISED_CHANGES_TASK"}}


def check(row) -> list[str]:
    return [f"{k}={row[k]!r}" for k, ok in ALLOWED.items() if row[k].strip().upper() not in ok]


def flagged(row) -> bool:
    """A pair is flagged if the task meaning changed, the gold answer is not valid, the wording is ambiguous,
    it reads as unnatural, or a currency localisation changes the task. AWKWARD alone is not a flag."""
    v = {k: row[k].strip().upper() for k in ALLOWED}
    return (v["meaning"] == "CHANGED" or v["answer_valid"] == "NO" or v["ambiguity"] == "AMBIGUOUS"
            or v["naturalness"] == "UNNATURAL" or v["currency"] == "LOCALISED_CHANGES_TASK")
