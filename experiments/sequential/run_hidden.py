"""Hidden-case runs, only after both proposal sequences are frozen. Refuses unless
  * git tag r4-dev-frozen exists and data/protocol/versions.json is identical to the tagged copy,
  * each model has v0 plus five decided proposals.
Then runs every version (v0 + 5 proposals) 12 times at T = 0.7 (runs 0-11) on data/items/r4_hidden.jsonl into
data/raw/r4_hidden_<model>.sqlite, one model per GPU. Usage: .venv/bin/python experiments/sequential/run_hidden.py MODEL GPU"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
model, gpu = sys.argv[1], sys.argv[2]
tagged = subprocess.run(["git", "show", "r4-dev-frozen:data/protocol/versions.json"], cwd=ROOT, capture_output=True, text=True)
if tagged.returncode:
    sys.exit("tag r4-dev-frozen missing: freeze the development sequences first")
vs = json.loads((ROOT / "data/protocol/versions.json").read_text())
if json.loads(tagged.stdout) != vs:
    sys.exit("versions.json differs from the frozen copy")
mine = [v for v in vs if v["model"] == model and not v.get("withdrawn")]
assert len(mine) == 6 and all("adopted" in v for v in mine if v["parent"]), "need v0 + 5 decided proposals"
srv = {"qwen3": "qwen3-8b-bf16", "llama31": "llama31-8b-bf16"}[model]
env = {**os.environ, "GPU": gpu}
subprocess.run(["scripts/serve.sh", srv, "start"], cwd=ROOT, env=env, check=True)
try:
    for v in mine:
        for attempt in range(3):
            r = subprocess.run([sys.executable, "scripts/build_runs.py", "--db", f"data/raw/r4_hidden_{model}.sqlite",
                                "--items", "data/items/r4_hidden.jsonl", "--configs", "configs/sequential.json", "--config",
                                v["name"], "--runs", "0-11", "--port-offset", "0" if gpu == "1" else "100"], cwd=ROOT, env=env)
            if r.returncode == 0:
                break
            subprocess.run(["scripts/serve.sh", srv, "stop"], cwd=ROOT, env=env)
            subprocess.run(["scripts/serve.sh", srv, "start"], cwd=ROOT, env=env, check=True)
        else:
            sys.exit(f"{v['name']} failed 3 times")
finally:
    subprocess.run(["scripts/serve.sh", srv, "stop"], cwd=ROOT, env=env)
print("hidden runs done", model)
