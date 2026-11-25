"""Public multilingual benchmarks as external validation (the paper's main evidence stays the
fresh controlled benchmark, which is uncontaminated and has exact oracles).

Dataset      Languages (ours)       Answer      Source                         Verified here?
-----------  ---------------------  ----------  -----------------------------  ---------------------------
mgsm (Rev2)  en es zh sw (no hi)    integer     GitHub (google-research-       yes: downloaded, parsed
                                                datasets/MGSM-Rev2)
xquad        en es zh hi (no sw)    span        GitHub (google-deepmind/xquad) yes: downloaded, parsed
belebele     en es zh hi sw         A-D choice  Belebele.zip or HF             format from README only
global_mmlu  en es zh hi sw         A-D choice  HF (CohereLabs/Global-MMLU)    format from dataset card only

Every item keeps the common schema (item_id, case_id, task, invariant, language, paraphrase,
question, context_lines, answer, answer_type, ...). case_id links the parallel versions of one
question across languages. Loaders refuse non-parallel or malformed data loudly.

Families for the `amplified` policy: global_mmlu = same subject, xquad = same article;
mgsm and belebele have none (run analyses on them with --policies excluding amplified).
"""
from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

import numpy as np

from .languages import NO_SPACE_LANGUAGES

DATASETS = ["mgsm", "xquad", "belebele", "global_mmlu"]
LETTERS = "ABCD"

_SENT_SPLIT = re.compile(r"(?<=[.!?।])\s+|(?<=[。！？])")


def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENT_SPLIT.split(text) if s and s.strip()]


def _download(url: str, path: Path) -> Path:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=120) as resp:
            path.write_bytes(resp.read())
    return path


def _item(task, case_id, lang, question, answer, answer_type, invariant, context_lines=(), options=None,
          validated=True, source=""):
    it = {"item_id": f"{case_id}-{lang}-p0", "case_id": case_id, "task": task, "invariant": invariant,
          "language": lang, "paraphrase": 0, "question": question, "context_lines": list(context_lines),
          "answer": answer, "answer_type": answer_type, "render": f"human:{source or task}", "validated": validated}
    if options is not None:
        it["options"] = list(options)
    return it


def _sample_keys(keys: list, n: int | None, seed: int) -> list:
    if n is None or n >= len(keys):
        return keys
    rng = np.random.default_rng(seed)
    return [keys[i] for i in sorted(rng.choice(len(keys), size=n, replace=False))]


# ----------------------------------------------------------------------------- MGSM / MGSM-Rev2
MGSM_LANGUAGES = ["bn", "de", "en", "es", "fr", "ja", "ru", "sw", "te", "th", "zh"]
MGSM_URLS = {
    "rev2": "https://raw.githubusercontent.com/google-research-datasets/MGSM-Rev2/main/MGSM-Rev2/mgsm_{lang}.tsv",
    "original": "https://raw.githubusercontent.com/google-research/url-nlp/main/mgsm/mgsm_{lang}.tsv",
}


def parse_mgsm_tsv(path: Path) -> list[tuple[str, str]]:
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            q, a = line.rsplit("\t", 1)
            a = a.strip().replace(",", "")
            int(a)
            rows.append((q.strip(), a))
    return rows


def load_mgsm(languages=("en", "es", "zh", "sw"), cache_dir="data/external", revision: str = "rev2",
              n: int | None = None, seed: int = 0) -> list[dict]:
    """MGSM-Rev2 (Peter et al. 2025) corrects translation errors of MGSM (Shi et al. 2022);
    answers are unchanged. 250 problems; no Hindi. Likely in training data: use relatively."""
    bad = [l for l in languages if l not in MGSM_LANGUAGES]
    if bad:
        raise ValueError(f"MGSM has no {bad}; available: {MGSM_LANGUAGES}")
    per = {l: parse_mgsm_tsv(_download(MGSM_URLS[revision].format(lang=l),
                                       Path(cache_dir) / f"mgsm_{revision}" / f"mgsm_{l}.tsv")) for l in languages}
    lens = {len(v) for v in per.values()}
    if len(lens) != 1:
        raise ValueError(f"MGSM files are not parallel (lengths {lens})")
    ref = per[languages[0]]
    keep = _sample_keys(list(range(len(ref))), n, seed)
    items = []
    for lang, rows in per.items():
        for i in keep:
            q, a = rows[i]
            if a != ref[i][1]:
                raise ValueError(f"MGSM problem {i}: answer differs between languages")
            items.append(_item("mgsm", f"mgsm-{i:03d}", lang, q, a, "int", "mgsm", source=f"mgsm-{revision}"))
    return items


# ----------------------------------------------------------------------------- XQuAD
XQUAD_LANGUAGES = ["ar", "de", "el", "en", "es", "hi", "ro", "ru", "th", "tr", "vi", "zh"]
XQUAD_URL = "https://raw.githubusercontent.com/google-deepmind/xquad/master/xquad.{lang}.json"


def load_xquad(languages=("en", "es", "zh", "hi"), cache_dir="data/external", n: int | None = None,
               seed: int = 0) -> list[dict]:
    """XQuAD (Artetxe et al. 2020): 1,190 SQuAD questions over 240 paragraphs, professionally
    translated, parallel by question id. Answers are text spans (language-specific strings),
    so the oracle is a lenient span match: noisier than our language-neutral answers.
    Paragraphs are split into sentences, so `retrieval_k` releases become a real retriever change."""
    bad = [l for l in languages if l not in XQUAD_LANGUAGES]
    if bad:
        raise ValueError(f"XQuAD has no {bad}; available: {XQUAD_LANGUAGES}")
    per = {}
    for lang in languages:
        d = json.loads(_download(XQUAD_URL.format(lang=lang), Path(cache_dir) / "xquad" / f"xquad.{lang}.json")
                       .read_text(encoding="utf-8"))
        rows = {}
        for a_i, art in enumerate(d["data"]):
            for para in art["paragraphs"]:
                for qa in para["qas"]:
                    rows[qa["id"]] = (a_i, para["context"], qa["question"], qa["answers"][0]["text"])
        per[lang] = rows
    ids = sorted(set.intersection(*(set(v) for v in per.values())))
    if any(len(v) != len(ids) for v in per.values()):
        raise ValueError("XQuAD files are not parallel")
    items = []
    for qid in _sample_keys(ids, n, seed):
        for lang in languages:
            art, ctx, q, ans = per[lang][qid]
            items.append(_item("xquad", f"xquad-{qid}", lang, q, ans, "span", f"xquad:article{art:02d}",
                               split_sentences(ctx)))
    return items


# ----------------------------------------------------------------------------- Belebele
BELEBELE_CODES = {"en": "eng_Latn", "es": "spa_Latn", "zh": "zho_Hans", "hi": "hin_Deva", "sw": "swh_Latn"}
BELEBELE_FIELDS = ["link", "question_number", "flores_passage", "question",
                   "mc_answer1", "mc_answer2", "mc_answer3", "mc_answer4", "correct_answer_num"]


def _belebele_rows(code: str, source: str) -> list[dict]:
    if source == "hf":
        from datasets import load_dataset  # pip install datasets
        return [dict(r) for r in load_dataset("facebook/belebele", code, split="test")]
    hits = list(Path(source).rglob(f"{code}.jsonl")) + list(Path(source).rglob(f"{code}.json"))
    if not hits:
        raise FileNotFoundError(f"no {code}.jsonl under {source}: unzip Belebele.zip there, or use --source hf")
    with hits[0].open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_belebele(languages=("en", "es", "zh", "hi", "sw"), source: str = "data/external/belebele",
                  n: int | None = None, seed: int = 0) -> list[dict]:
    """Belebele (Bandarkar et al. 2024): 900 multiple-choice reading-comprehension questions over
    488 FLORES-200 passages, fully parallel. A question is identified by (link, question_number);
    correct_answer_num is 1-indexed. Download: https://dl.fbaipublicfiles.com/belebele/Belebele.zip
    (unzip into `source`) or source="hf" with the `datasets` library."""
    per = {}
    for lang in languages:
        rows = _belebele_rows(BELEBELE_CODES[lang], source)
        missing = [f for f in BELEBELE_FIELDS if f not in rows[0]]
        if missing:
            raise ValueError(f"Belebele {lang}: missing columns {missing}; found {sorted(rows[0])}")
        per[lang] = {(r["link"], str(r.get("split", "")), str(r["question_number"])): r for r in rows}
    keys = sorted(set.intersection(*(set(v) for v in per.values())))
    if any(len(v) != len(keys) for v in per.values()):
        raise ValueError("Belebele languages are not parallel")
    index = {k: i for i, k in enumerate(keys)}
    items = []
    for key in _sample_keys(keys, n, seed):
        for lang in languages:
            r = per[lang][key]
            options = [r[f"mc_answer{j}"] for j in range(1, 5)]
            answer = LETTERS[int(r["correct_answer_num"]) - 1]
            items.append(_item("belebele", f"bele-{index[key]:04d}", lang, r["question"], answer, "choice",
                               "belebele", split_sentences(r["flores_passage"]), options))
    return items


# ----------------------------------------------------------------------------- Global-MMLU
GMMLU_FIELDS = ["sample_id", "question", "option_a", "option_b", "option_c", "option_d", "answer"]


def _gmmlu_rows(lang: str, source: str) -> list[dict]:
    if source == "hf":
        from datasets import load_dataset  # pip install datasets
        last = None
        for repo in ("CohereLabs/Global-MMLU", "CohereForAI/Global-MMLU"):
            try:
                return [dict(r) for r in load_dataset(repo, lang, split="test")]
            except Exception as e:  # noqa: BLE001
                last = e
        raise RuntimeError(f"could not load Global-MMLU {lang} from the Hub: {last}")
    import pandas as pd
    base = Path(source)
    for ext, reader in ((".parquet", pd.read_parquet), (".jsonl", lambda p: pd.read_json(p, lines=True)),
                        (".csv", pd.read_csv)):
        p = base / f"{lang}{ext}"
        if p.exists():
            return reader(p).to_dict(orient="records")
    raise FileNotFoundError(f"no {lang}.parquet/.jsonl/.csv in {source}; or use --source hf")


MISALIGNED_SUBJECT_SHARE = 0.05


def _misaligned(full: dict[str, dict[str, dict]], languages) -> tuple[dict, set]:
    """Subjects in which more than MISALIGNED_SUBJECT_SHARE of the questions (full test split)
    have a gold answer that differs from languages[0] in some language, and every such question."""
    keys = set.intersection(*(set(v) for v in full.values()))
    bad = {k for k in keys if len({str(full[l][k]["answer"]).strip().upper() for l in languages}) > 1}
    per_subject: dict[str, list[int]] = {}
    for k in keys:
        s = per_subject.setdefault(str(full[languages[0]][k].get("subject", "unknown")), [0, 0])
        s[0] += k in bad
        s[1] += 1
    subjects = {s: {"mismatched": m, "questions": q} for s, (m, q) in sorted(per_subject.items())
                if m > MISALIGNED_SUBJECT_SHARE * q}
    return subjects, bad


def load_global_mmlu(languages=("en", "es", "zh", "hi", "sw"), source: str = "hf", subset: str = "CA",
                     n: int | None = 1000, seed: int = 0, drop_misaligned: bool = False,
                     report: dict | None = None) -> list[dict]:
    """Global-MMLU (Singh et al. 2025). subset="CA" keeps culturally agnostic questions
    (cultural_sensitivity_label == "CA"; only the annotated part carries labels), "CS" the
    culturally sensitive ones, "all" everything. Parallel by sample_id. Translation quality
    differs by language (see the dataset card), so items are NOT marked validated.
    drop_misaligned: rows whose gold answer differs across languages are not parallel (e.g. the
    zh rows of high_school_world_history hold other questions); drop every subject where this
    affects more than 5% of the subject's questions (coincidental answer matches inside such a
    block cannot be detected), then any remaining mismatched question. Without it, mismatches
    stop the loader. `report` (a dict) receives what was dropped."""
    per, full = {}, {}
    for lang in languages:
        rows = _gmmlu_rows(lang, source)
        missing = [f for f in GMMLU_FIELDS if f not in rows[0]]
        if missing:
            raise ValueError(f"Global-MMLU {lang}: missing columns {missing}; found {sorted(rows[0])}")
        full[lang] = {str(r["sample_id"]): r for r in rows}
        if subset != "all":
            if "cultural_sensitivity_label" not in rows[0]:
                raise ValueError("no cultural_sensitivity_label column; use subset='all'")
            rows = [r for r in rows if str(r.get("cultural_sensitivity_label")) == subset]
        per[lang] = {str(r["sample_id"]): r for r in rows}
    keys = sorted(set.intersection(*(set(v) for v in per.values())))
    if drop_misaligned:
        subjects, bad = _misaligned(full, languages)
        keep = [k for k in keys if str(per[languages[0]][k].get("subject", "unknown")) not in subjects]
        dropped_q = sorted(k for k in keep if k in bad)
        keys = [k for k in keep if k not in bad]
        if report is not None:
            report.update(dropped_subjects=subjects, dropped_questions=dropped_q,
                          pool_after_drop=len(keys), share_threshold=MISALIGNED_SUBJECT_SHARE)
    if not keys:
        raise ValueError("no sample_id present in all requested languages")
    items = []
    for i, key in enumerate(_sample_keys(keys, n, seed)):
        ref_answer = str(per[languages[0]][key]["answer"]).strip().upper()
        for lang in languages:
            r = per[lang][key]
            answer = str(r["answer"]).strip().upper()
            if answer != ref_answer:
                raise ValueError(f"Global-MMLU {key}: answer differs between languages")
            subject = str(r.get("subject", "unknown"))
            items.append(_item("global_mmlu", f"gmmlu-{re.sub(r'[^A-Za-z0-9]+', '_', key)}", lang, r["question"],
                               answer, "choice", f"global_mmlu:{subject}",
                               options=[r[f"option_{c}"] for c in "abcd"], validated=None,
                               source=f"global-mmlu-{subset}"))
    return items


def load_external(dataset: str, languages, source: str | None = None, n: int | None = None, seed: int = 0,
                  **kw) -> list[dict]:
    if dataset == "mgsm":
        return load_mgsm(languages, source or "data/external", kw.get("revision", "rev2"), n, seed)
    if dataset == "xquad":
        return load_xquad(languages, source or "data/external", n, seed)
    if dataset == "belebele":
        return load_belebele(languages, source or "data/external/belebele", n, seed)
    if dataset == "global_mmlu":
        return load_global_mmlu(languages, source or "hf", kw.get("subset", "CA"), n, seed,
                                kw.get("drop_misaligned", False), kw.get("report"))
    raise ValueError(f"unknown dataset {dataset}; choose from {DATASETS}")


def join_passage(lines: list[str], language: str) -> str:
    return ("" if language in NO_SPACE_LANGUAGES else " ").join(lines)
