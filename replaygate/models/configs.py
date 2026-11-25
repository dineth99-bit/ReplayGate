"""Release configurations.

configs.json:
{
  "defaults": {"max_tokens": 384, "prompt": "v1"},
  "configs": [
    {"name": "qwen7b-fp16", "family": "qwen2.5", "size": "7B", "quant": "fp16",
     "base_url": "http://localhost:8000", "model": "Qwen/Qwen2.5-7B-Instruct",
     "artifact": "hf:Qwen/Qwen2.5-7B-Instruct@<revision>"},
    {"name": "qwen7b-q4", "mechanism": "quantization", ...},
    ...
  ],
  "groups": [
    {"name": "qwen2.5-7b", "baseline": "qwen7b-fp16",
     "candidates": ["qwen7b-q8", "qwen7b-q4", "qwen3b-fp16", "qwen7b-cot", "qwen7b-k2", "llama8b-fp16"]}
  ]
}

`mechanism` labels a candidate's change relative to its group baseline: quantization,
model_size, model_swap, prompt, retriever. A group may override it with
"mechanisms": {"llama8b-fp16": "model_swap"} (a baseline reused as another group's candidate). A group is one family's experiment; reporting
variance across groups answers "does it hold beyond one model family?".
Fields like `artifact`, `quant`, `server`, `server_version` are free text that goes into
the manifest; fill them in exactly (model revision, GGUF file hash, engine version).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

MECHANISMS = ["quantization", "model_size", "model_swap", "prompt", "retriever"]


def load_configs(path: str | Path) -> dict:
    doc = json.loads(Path(path).read_text())
    defaults = doc.get("defaults", {})
    configs = [{**defaults, **c} for c in doc["configs"]]
    names = [c["name"] for c in configs]
    if len(set(names)) != len(names):
        raise ValueError("config names must be unique")
    by_name = {c["name"]: c for c in configs}
    for g in doc["groups"]:
        for n in [g["baseline"], *g["candidates"]]:
            if n not in by_name:
                raise ValueError(f"group {g['name']} references unknown config {n}")
        for n in g["candidates"]:
            m = mechanism_of(g, by_name[n])
            if m not in MECHANISMS:
                raise ValueError(f"candidate {n} needs a mechanism in {MECHANISMS}, got {m!r}")
    return {"configs": configs, "groups": doc["groups"], "by_name": by_name,
            "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest()}


def mechanism_of(group: dict, config: dict) -> str | None:
    """A candidate's mechanism within a group. The group's "mechanisms" map overrides the
    config's own field, so one family's baseline can be another group's model_swap."""
    return group.get("mechanisms", {}).get(config["name"]) or config.get("mechanism")


def used_configs(doc: dict) -> list[dict]:
    names = []
    for g in doc["groups"]:
        for n in [g["baseline"], *g["candidates"]]:
            if n not in names:
                names.append(n)
    return [doc["by_name"][n] for n in names]
