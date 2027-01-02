"""Anthropic Claude multi-capability pipeline on one SUPRSONIC_API_KEY (2027).

Chains live Google search, anti-bot Markdown scraping, YouTube/TikTok captions,
and speaker-diarized audio transcription using a single Suprsonic API key.
"""
import json
import os
import urllib.request
import anthropic

SUPRSONIC_KEY = os.environ["SUPRSONIC_API_KEY"]

def call_suprsonic(path: str, payload: dict) -> dict:
    req = urllib.request.Request(
        f"https://suprsonic.ai{path}",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {SUPRSONIC_KEY}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))

TOOLS = [
    {
        "name": "web_search",
        "description": "Run a live Google SERP search via Suprsonic (/v1/search).",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "num_results": {"type": "integer", "default": 5},
            },
            "required": ["query"],
        },
    },
    {
        "name": "scrape_markdown",
        "description": "Scrape any webpage (including anti-bot JS sites) into clean Markdown via Suprsonic (/v1/scrape).",
        "input_schema": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        },
    },
    {
        "name": "video_info_and_captions",
        "description": "Fetch metadata and timed captions from YouTube, TikTok, Instagram, X, or Facebook (/v1/video/info).",
        "input_schema": {
            "type": "object",
            "properties": {"url": {"type": "string"}},
            "required": ["url"],
        },
    },
    {
        "name": "transcribe_audio",
        "description": "Generate a speaker-labeled transcript from any audio or video URL (/v1/audio/transcribe).",
        "input_schema": {
            "type": "object",
            "properties": {"audio_url": {"type": "string"}},
            "required": ["audio_url"],
        },
    },
]

TOOL_DISPATCH = {
    "web_search": lambda inp: call_suprsonic("/v1/search", {"query": inp["query"], "num_results": inp.get("num_results", 5)}),
    "scrape_markdown": lambda inp: call_suprsonic("/v1/scrape", {"url": inp["url"], "output": "markdown"}),
    "video_info_and_captions": lambda inp: call_suprsonic("/v1/video/info", {"url": inp["url"], "captions": True}),
    "transcribe_audio": lambda inp: call_suprsonic("/v1/audio/transcribe", {"audio_url": inp["audio_url"], "speaker_labels": True}),
}

def run_agent(prompt: str) -> str:
    client = anthropic.Anthropic()
    messages = [{"role": "user", "content": prompt}]
    for _ in range(6):
        resp = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1500,
            tools=TOOLS,
            messages=messages,
        )
        if resp.stop_reason != "tool_use":
            return "".join(b.text for b in resp.content if getattr(b, "type", "") == "text")
        messages.append({"role": "assistant", "content": resp.content})
        results = []
        for block in resp.content:
            if block.type == "tool_use":
                out = TOOL_DISPATCH[block.name](block.input)
                results.append({"type": "tool_result", "tool_use_id": block.id, "content": json.dumps(out)[:12000]})
        messages.append({"role": "user", "content": results})
    return "Max tool turns reached."

if __name__ == "__main__":
    print(run_agent("Search for Suprsonic unified API capabilities and scrape https://suprsonic.ai/mcp to summarize the hosted MCP endpoints."))
