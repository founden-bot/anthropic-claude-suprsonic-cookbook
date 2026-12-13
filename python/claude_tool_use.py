"""Anthropic Messages API tool_use loop calling Suprsonic search, scrape, and site-intel."""

from __future__ import annotations

import json
import os
import sys
from typing import Any

import anthropic
import httpx

SUPRSONIC_BASE = "https://suprsonic.ai"
UA = "anthropic-claude-suprsonic-cookbook/0.1.0"

TOOLS = [
    {
        "name": "suprsonic_search",
        "description": "Search Google Web, News, or Maps ($3/1k SERP).",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "mode": {"type": "string", "enum": ["serp", "ai", "deep"], "default": "serp"},
                "num_results": {"type": "integer", "default": 5},
            },
            "required": ["query"],
        },
    },
    {
        "name": "suprsonic_scrape",
        "description": "Scrape any URL into clean Markdown ($1/1k fast, $5/1k JS).",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {"type": "string"},
                "mode": {"type": "string", "enum": ["fast", "standard", "thorough"], "default": "fast"},
            },
            "required": ["url"],
        },
    },
    {
        "name": "suprsonic_site_intel",
        "description": "Inspect website tech stack, WHOIS, and DNS ($2/1k).",
        "input_schema": {
            "type": "object",
            "properties": {"domain": {"type": "string"}, "mode": {"type": "string", "default": "overview"}},
            "required": ["domain"],
        },
    },
]

ENDPOINTS = {
    "suprsonic_search": "/v1/search",
    "suprsonic_scrape": "/v1/scrape",
    "suprsonic_site_intel": "/v1/sites/intel",
}


def call_suprsonic(name: str, payload: dict[str, Any]) -> str:
    key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
    if not key:
        raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
    with httpx.Client(timeout=45.0) as http:
        r = http.post(
            f"{SUPRSONIC_BASE}{ENDPOINTS[name]}",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": UA},
            json=payload,
        )
        r.raise_for_status()
        return json.dumps(r.json().get("data"), ensure_ascii=False)[:6000]


def main(prompt: str) -> None:
    client = anthropic.Anthropic()
    model = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-5")
    messages: list[dict[str, Any]] = [{"role": "user", "content": prompt}]

    for _ in range(5):
        resp = client.messages.create(model=model, max_tokens=1024, tools=TOOLS, messages=messages)
        tool_uses = [b for b in resp.content if b.type == "tool_use"]
        if not tool_uses:
            for block in resp.content:
                if block.type == "text":
                    print(block.text)
            return
        messages.append({"role": "assistant", "content": resp.content})
        results = []
        for tu in tool_uses:
            results.append({
                "type": "tool_result",
                "tool_use_id": tu.id,
                "content": call_suprsonic(tu.name, dict(tu.input)),
            })
        messages.append({"role": "user", "content": results})


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "Search for Suprsonic unified API pricing and summarize the prepaid packs.")
