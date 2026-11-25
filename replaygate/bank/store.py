"""The outcome bank: every (config, item, run) outcome, stored once, reused by every analysis.

fails[mode][c, i, r] in {0, 1}, 255 = missing. Modes: "t" (sampling temperature) and
"t0" (temperature 0). parsed[...] = 1 if an answer could be extracted at all.
Optional (real banks only): format_ok[...] = 1 if the answer was on the "####" line as
instructed; think[...] = 1 if the response had a non-empty <think> block.
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

MISSING = 255
ITEM_FIELDS = ["item_id", "case_id", "task", "invariant", "language", "paraphrase", "answer_type", "validated"]


@dataclass
class Bank:
    items: pd.DataFrame
    configs: list[dict]
    groups: list[dict]
    fails: dict[str, np.ndarray]
    parsed: dict[str, np.ndarray]
    temperatures: dict[str, float]
    manifest: dict = field(default_factory=dict)
    format_ok: dict[str, np.ndarray] = field(default_factory=dict)
    think: dict[str, np.ndarray] = field(default_factory=dict)

    def cidx(self, name: str) -> int:
        for k, c in enumerate(self.configs):
            if c["name"] == name:
                return k
        raise KeyError(name)

    @property
    def modes(self) -> list[str]:
        return [m for m in ("t", "t0") if m in self.fails]

    def save(self, path: str | Path) -> None:
        arrays = {}
        for m in self.modes:
            arrays[f"fails__{m}"] = self.fails[m]
            arrays[f"parsed__{m}"] = self.parsed[m]
            for name, d in (("format_ok", self.format_ok), ("think", self.think)):
                if m in d:
                    arrays[f"{name}__{m}"] = d[m]
        meta = {"items": self.items[ITEM_FIELDS].to_dict(orient="records"), "configs": self.configs,
                "groups": self.groups, "temperatures": self.temperatures, "manifest": self.manifest}
        np.savez_compressed(path, meta=np.frombuffer(json.dumps(meta, ensure_ascii=False).encode(), dtype=np.uint8),
                            **arrays)

    @classmethod
    def load(cls, path: str | Path) -> "Bank":
        z = np.load(path)
        meta = json.loads(bytes(z["meta"]).decode())
        modes = [k.split("__")[1] for k in z.files if k.startswith("fails__")]
        return cls(items=pd.DataFrame(meta["items"]), configs=meta["configs"], groups=meta["groups"],
                   fails={m: z[f"fails__{m}"] for m in modes}, parsed={m: z[f"parsed__{m}"] for m in modes},
                   temperatures=meta["temperatures"], manifest=meta.get("manifest", {}),
                   format_ok={m: z[f"format_ok__{m}"] for m in modes if f"format_ok__{m}" in z.files},
                   think={m: z[f"think__{m}"] for m in modes if f"think__{m}" in z.files})

    def fill_missing(self, rng: np.random.Generator) -> dict[str, int]:
        """Impute missing runs by resampling available runs of the same (config, item).
        Returns counts per mode; (config, item) pairs with no runs at all raise."""
        counts = {}
        for m in self.modes:
            f = self.fails[m]
            miss = f == MISSING
            counts[m] = int(miss.sum())
            if not counts[m]:
                continue
            for c, i in zip(*np.nonzero(miss.any(axis=2))):
                avail = f[c, i][f[c, i] != MISSING]
                if len(avail) == 0:
                    raise ValueError(f"no runs at all for config {self.configs[c]['name']} item {self.items.item_id[i]} ({m})")
                holes = f[c, i] == MISSING
                f[c, i, holes] = rng.choice(avail, size=int(holes.sum()))
        return counts

    def summary(self) -> pd.DataFrame:
        rows = []
        for m in self.modes:
            for c, cfg in enumerate(self.configs):
                raw = self.fails[m][c]
                ok = raw != MISSING
                f = np.where(ok, raw, 0).astype(float)
                p = np.where(ok, self.parsed[m][c], 0).astype(float)
                fo = np.where(ok, self.format_ok[m][c], 0).astype(float) if m in self.format_ok else None
                th = np.where(ok, self.think[m][c], 0) if m in self.think else None
                for lang, idx in self.items.groupby("language").indices.items():
                    n = ok[idx].sum()
                    rows.append({"mode": m, "config": cfg["name"], "language": lang,
                                 "fail_rate": float(f[idx].sum() / n) if n else float("nan"),
                                 "parse_fail_rate": float(1 - p[idx].sum() / n) if n else float("nan"),
                                 "format_ok_rate": float(fo[idx].sum() / n) if fo is not None and n else float("nan"),
                                 "think_nonempty": int(th[idx].sum()) if th is not None else float("nan"),
                                 "runs": raw.shape[1], "missing": int((~ok[idx]).sum())})
        return pd.DataFrame(rows)
