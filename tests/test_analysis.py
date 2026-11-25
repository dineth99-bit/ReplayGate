import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import numpy as np
import pytest

from replaygate.analysis.experiments import AnalysisConfig, rtm_table
from replaygate.analysis.gates import FreshReplay, Representative, StaleMcNemar, Stratified
from replaygate.analysis.pipeline import analyze
from replaygate.analysis.suites import build_suite, incidents
from replaygate.analysis.world import World
from replaygate.bank.builder import build, export
from replaygate.bank.sim import simulate_bank
from replaygate.models.configs import load_configs, used_configs
from replaygate.tasks import generate_items, write_items

ALPHA = 0.05


@pytest.fixture(scope="module")
def world():
    bank = simulate_bank(generate_items(cases_per_task=120, seed=2), runs=24, t0_runs=3, seed=4)
    return World(bank, "t")


def test_pools_are_disjoint(world):
    p = world.pools
    assert not (set(p.select) & set(p.gate)) and not (set(p.gate) & set(p.truth))


def test_population_delta_is_traffic_weighted_language_delta(world):
    b, c = world.bank.cidx("A-fp16"), world.bank.cidx("A-q4")
    d = world.d_lang(c, b)
    assert world.d_pop(c, b) == pytest.approx(sum(world.traffic[l] * d[l] for l in world.langs), abs=1e-9)


def _aa_rate(world, gate, n=300, seed=0):
    rng = np.random.default_rng(seed)
    b = world.bank.cidx("A-fp16")
    blocks = 0
    for _ in range(n):
        inc = incidents(world, b, 3000, rng)
        s = build_suite("replay", world, b, inc, 200, rng)
        blocks += gate.decide(world, rng, b, b, s, k=1).block
    return blocks / n


@pytest.mark.parametrize("gate", [FreshReplay(ALPHA), Representative(ALPHA, 800),
                                  Stratified(ALPHA, False, 800, test="fixed"),
                                  Stratified(ALPHA, False, 800, test="betting")])
def test_fresh_gates_are_calibrated_under_aa(world, gate):
    assert _aa_rate(world, gate) <= ALPHA + 0.04


def test_stale_gate_never_blocks_on_replay_suite(world):
    rng = np.random.default_rng(1)
    b, c = world.bank.cidx("A-fp16"), world.bank.cidx("A-k2")  # truly worse
    inc = incidents(world, b, 3000, rng)
    s = build_suite("replay", world, b, inc, 200, rng)
    assert s.stale.all()
    assert not any(StaleMcNemar(ALPHA).decide(world, rng, b, c, s).block for _ in range(30))


def test_cross_rendered_suite_contains_whole_cases(world):
    rng = np.random.default_rng(2)
    b = world.bank.cidx("A-fp16")
    s = build_suite("cross_rendered", world, b, incidents(world, b, 3000, rng), 100, rng)
    cases = world.case_of[s.items]
    full = [c for c in set(cases) if (cases == c).sum() == len(world.langs)]
    assert len(full) >= len(set(cases)) - 1  # every case except possibly the truncated last one


def test_rtm_prediction_matches_simulation(world):
    rng = np.random.default_rng(3)
    b = world.bank.cidx("A-fp16")
    pred = rtm_table(world, world.bank.groups[0], 3000).iloc[0]["predicted_rerun_fail_rate_on_replay"]
    obs = np.mean([world.draw(b, build_suite("replay", world, b, incidents(world, b, 3000, rng), 300, rng).items, rng).mean()
                   for _ in range(150)])
    assert obs == pytest.approx(pred, abs=0.02)


# ----------------------------------------------------------------------------- end to end, real-model path
class _FakeLLM(BaseHTTPRequestHandler):
    """OpenAI-compatible stand-in. Knows the gold answers; each model has a per-language error
    rate, so the bank gets real structure. Temperature 0 answers deterministically."""
    answers: dict = {}
    err = {"good": {"en": 0.05, "es": 0.08, "zh": 0.1, "hi": 0.15, "sw": 0.25},
           "bad": {"en": 0.06, "es": 0.12, "zh": 0.3, "hi": 0.35, "sw": 0.5}}

    def log_message(self, *a):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        q = body["messages"][0]["content"]
        gold, lang = next(((g, l) for text, (g, l) in self.answers.items() if text in q), ("0", "en"))
        r = np.random.default_rng(abs(hash((q, body.get("seed"), body["model"]))) % 2**32)
        u = r.random() if body["temperature"] > 0 else (abs(hash((q, body["model"]))) % 1000) / 1000
        wrong = "R-0000" if gold.startswith("R-") else ("A" if gold in "BCD" else ("B" if gold == "A" else "999999"))
        ans = gold if u > self.err[body["model"]][lang] else wrong
        data = json.dumps({"choices": [{"message": {"content": f"Reasoning... #### {ans}"}}]}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def test_end_to_end_real_model_path(tmp_path):
    items = generate_items(cases_per_task=8, paraphrases=1, seed=5)
    for k in range(6):  # multiple-choice items in the external-benchmark format
        for lang in ("en", "sw"):
            items.append({"item_id": f"mc-{k}-{lang}-p0", "case_id": f"mc-{k}", "task": "belebele",
                          "invariant": "belebele", "language": lang, "paraphrase": 0,
                          "question": f"Question number {k} in {lang}?", "context_lines": [f"Passage {k}."],
                          "options": ["w", "x", "y", "z"], "answer": "ABCD"[k % 4], "answer_type": "choice",
                          "render": "test", "validated": True})
    write_items(items, tmp_path / "items.jsonl", {})
    _FakeLLM.answers = {it["question"]: (it["answer"], it["language"]) for it in items}

    class Srv(ThreadingHTTPServer):
        request_queue_size = 128
        daemon_threads = True

    srv = Srv(("127.0.0.1", 0), _FakeLLM)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{srv.server_address[1]}"
    cfg_path = tmp_path / "configs.json"
    cfg_path.write_text(json.dumps({
        "defaults": {"base_url": url, "max_tokens": 64},
        "configs": [{"name": "base", "model": "good"}, {"name": "q4", "model": "bad", "mechanism": "quantization"},
                    {"name": "k2", "model": "good", "retrieval_k": 2, "mechanism": "retriever"}],
        "groups": [{"name": "fake", "baseline": "base", "candidates": ["q4", "k2"]}]}))
    doc = load_configs(cfg_path)
    db = tmp_path / "bank.sqlite"
    build(db, items, doc, used_configs(doc), temperature=0.7, runs=6, t0_runs=1, workers=8,
          items_path=tmp_path / "items.jsonl", log=lambda *_: None)
    assert build(db, items, doc, used_configs(doc), 0.7, 6, 1, 8, dry_run=True, log=lambda *_: None) == 0  # resumable
    bank = export(db, items, doc, tmp_path / "bank.npz", tmp_path / "items.jsonl")
    assert bank.fails["t"].shape == (3, len(items), 6) and (bank.fails["t"] != 255).all()
    s = bank.summary()
    assert s.query("mode=='t' and config=='q4' and language=='sw'").fail_rate.iloc[0] > \
           s.query("mode=='t' and config=='base' and language=='sw'").fail_rate.iloc[0]
    cfg = AnalysisConfig().quick()
    cfg.n_aa, cfg.n_real, cfg.suite_size, cfg.n_prod, cfg.rep_n = 10, 5, 20, 300, 200
    tables = analyze(str(tmp_path / "bank.npz"), str(tmp_path / "out"), cfg, ["main"], log=lambda *_: None)
    assert {"type1_aa", "power", "language_blind_miss"} <= set(tables)
    assert (tmp_path / "out" / "summary.md").exists()
    srv.shutdown()


# ----------------------------------------------------------------------------- fix-then-add suites
def _fixed_suite(world, rng, size=200):
    from replaygate.analysis.suites import fixed_incidents
    b, src = world.bank.cidx("A-fp16"), world.bank.cidx("A-small")
    return build_suite("replay_fixed", world, b, fixed_incidents(world, b, src, 3000, rng), size, rng)


def test_fixed_suite_records_passes_and_stale_gates_overblock(world):
    """Selection on PASSING: under A/A at T>0 a rerun fails some verified items, so a gate
    comparing against the recorded passes blocks releases that did not change."""
    rng = np.random.default_rng(5)
    b = world.bank.cidx("A-fp16")
    blocks = 0
    for _ in range(40):
        s = _fixed_suite(world, rng)
        assert not s.stale.any()
        blocks += StaleMcNemar(ALPHA).decide(world, rng, b, b, s).block
    assert blocks / 40 > 0.5


def test_deterministic_decoding_flips_between_unfixed_and_fixed_suites():
    """T=0: an unfixed replay suite cannot show a regression (the baseline already fails every
    item); a fixed suite can (the baseline passes every item)."""
    bank = simulate_bank(generate_items(cases_per_task=120, seed=2), runs=24, t0_runs=3, seed=4)
    w0 = World(bank, "t0")
    rng = np.random.default_rng(6)
    b, c = bank.cidx("A-fp16"), bank.cidx("A-k2")  # truly worse release
    unfixed = [FreshReplay(ALPHA).decide(w0, rng, b, c, build_suite("replay", w0, b, incidents(w0, b, 3000, rng), 200, rng)).block
               for _ in range(20)]
    fixed = [FreshReplay(ALPHA).decide(w0, rng, b, c, _fixed_suite(w0, rng)).block for _ in range(20)]
    assert sum(unfixed) == 0 and sum(fixed) >= 15


def test_analyze_suite_compares_datasets(tmp_path):
    from replaygate.analysis.pipeline import analyze_suite
    for name, seed in (("a", 1), ("b", 2)):
        simulate_bank(generate_items(cases_per_task=40, seed=seed), runs=12, t0_runs=1, seed=seed).save(tmp_path / f"{name}.npz")
    cfg = AnalysisConfig().quick()
    cfg.n_aa, cfg.n_real, cfg.suite_size, cfg.rep_n = 10, 3, 40, 200
    cd = analyze_suite({"a": str(tmp_path / "a.npz"), "b": str(tmp_path / "b.npz")}, str(tmp_path / "suite"), cfg,
                       ["main"], log=lambda *_: None)
    assert set(cd["dataset"]) == {"a", "b"} and (tmp_path / "suite" / "cross_dataset.md").exists()
