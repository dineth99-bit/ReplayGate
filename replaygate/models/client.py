"""Minimal OpenAI-compatible chat client (stdlib only).

Works with llama.cpp `llama-server`, vLLM, Ollama, LM Studio and hosted APIs.
Config keys: base_url, model, api_key_env (NAME of the env var), max_tokens,
max_tokens_param ("max_tokens" | "max_completion_tokens"), send_seed (default True),
timeout (seconds), extra_body (dict merged into the request, e.g. {"top_p": 0.95}).
"""
from __future__ import annotations

import json
import os
import random
import time
import urllib.error
import urllib.request

RETRY_CODES = {408, 409, 429, 500, 502, 503, 504}


def _url(base_url: str, path: str) -> str:
    base = base_url.rstrip("/")
    return base + (path if base.endswith("/v1") else "/v1" + path)


def _headers(config: dict) -> dict:
    headers = {"Content-Type": "application/json"}
    key_env = config.get("api_key_env")
    if key_env:
        key = os.environ.get(key_env)
        if not key:
            raise RuntimeError(f"Environment variable {key_env} is not set (needed for {config['base_url']})")
        headers["Authorization"] = f"Bearer {key}"
    return headers


def chat(config: dict, messages: list[dict], temperature: float, seed: int, max_retries: int = 6) -> str:
    body = {"model": config["model"], "messages": messages, "temperature": float(temperature),
            config.get("max_tokens_param", "max_tokens"): int(config.get("max_tokens", 256))}
    if config.get("send_seed", True):
        body["seed"] = int(seed)
    body.update(config.get("extra_body", {}))
    url, data, headers = _url(config["base_url"], "/chat/completions"), json.dumps(body).encode(), _headers(config)
    for attempt in range(max_retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers)
            with urllib.request.urlopen(req, timeout=float(config.get("timeout", 300))) as resp:
                out = json.load(resp)
            return out["choices"][0]["message"].get("content") or ""
        except urllib.error.HTTPError as e:
            if e.code in RETRY_CODES and attempt < max_retries - 1:
                time.sleep(min(60.0, 2.0**attempt) + random.random())
                continue
            raise RuntimeError(f"HTTP {e.code} from {url}: {e.read().decode(errors='replace')[:500]}") from e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt < max_retries - 1:
                time.sleep(min(60.0, 2.0**attempt) + random.random())
                continue
            raise RuntimeError(f"Cannot reach {url}: {e}. Is the server running?") from e
    raise RuntimeError("unreachable")


def list_models(config: dict) -> dict:
    """Best-effort record of what the server reports, for the reproducibility manifest."""
    try:
        req = urllib.request.Request(_url(config["base_url"], "/models"), headers=_headers(config))
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.load(resp)
    except Exception as e:  # noqa: BLE001 - metadata only
        return {"error": str(e)}
