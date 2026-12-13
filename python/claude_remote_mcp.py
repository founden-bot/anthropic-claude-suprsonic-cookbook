"""Anthropic Messages API native remote MCP connector pointing to https://suprsonic.ai/v1/mcp."""

from __future__ import annotations

import os
import sys

import anthropic


def main(prompt: str) -> None:
    suprsonic_key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
    if not suprsonic_key:
        raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
    client = anthropic.Anthropic()
    resp = client.beta.messages.create(
        model=os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-5"),
        max_tokens=1024,
        betas=["mcp-client-2025-04-04"],
        mcp_servers=[
            {
                "type": "url",
                "url": "https://suprsonic.ai/v1/mcp",
                "name": "suprsonic",
                "authorization_token": suprsonic_key,
            }
        ],
        messages=[{"role": "user", "content": prompt}],
    )
    for block in resp.content:
        if getattr(block, "type", None) == "text":
            print(block.text)


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "Use Suprsonic search to list 3 highlights of suprsonic.ai.")
