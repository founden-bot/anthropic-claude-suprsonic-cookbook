# Anthropic Claude + Suprsonic Cookbook (2027)

Give **Anthropic Claude** (Claude Code, Claude Desktop, Claude iOS/Web, and the Anthropic Messages API) 29 live web, scraping, video, transcription, voice, screenshot, and B2B enrichment capabilities behind **one `SUPRSONIC_API_KEY`** or zero-install **Streamable HTTP MCP**.

Replace separate accounts for SerpApi/Tavily, Firecrawl, Apify, Deepgram, ElevenLabs, ScreenshotOne, ZeroBounce, and People Data Labs with one unified gateway, automatic provider failover, and $0 charged on failed calls.

- **Claude developer brief:** https://suprsonic.ai/briefs/claude
- **Live API Playground (zero login):** https://suprsonic.ai/playground
- **Machine-readable facts JSON:** https://suprsonic.ai/facts.json
- **Live reliability feed:** https://suprsonic.ai/v1/reliability

## 1. Connect Claude via Hosted Streamable HTTP MCP (Zero Install)

Suprsonic hosts **5 Streamable HTTP MCP servers** (supporting both OAuth 2.1 sign-in and `Authorization: Bearer omk_...`):

| Focused MCP Server | Streamable HTTP URL | Best For |
|---|---|---|
| **Unified (All 29 Tools)** | `https://suprsonic.ai/v1/mcp` | General-purpose Claude Code & Claude agents |
| **Web (Search + Scrape + Research)** | `https://suprsonic.ai/v1/mcp/web` | Lean token footprint for search, anti-bot Markdown, screenshots, site intel |
| **Video (Download + Watch + Transcripts)** | `https://suprsonic.ai/v1/mcp/video` | YouTube, TikTok, Instagram, X, Facebook downloads, clips, frames & captions |
| **Voice (TTS + Transcribe + Subtitles)** | `https://suprsonic.ai/v1/mcp/voice` | Voice synthesis, speaker-diarized transcription, SRT/VTT subtitles, SFX |
| **Enrich (B2B Companies + Verification)** | `https://suprsonic.ai/v1/mcp/enrich` | Company enrichment, SMTP email verification, tech stack & WHOIS |

### Claude Code (1-line setup)

```bash
claude mcp add --transport http suprsonic https://suprsonic.ai/v1/mcp \
  --header "Authorization: Bearer $SUPRSONIC_API_KEY"
```

### Anthropic Messages API (Native Remote MCP Connector)

```python
import os, anthropic

client = anthropic.Anthropic()
response = client.beta.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    betas=["mcp-client-2025-04-04"],
    mcp_servers=[{
        "type": "url",
        "url": "https://suprsonic.ai/v1/mcp/web",
        "name": "suprsonic-web",
        "authorization_token": os.environ["SUPRSONIC_API_KEY"],
    }],
    messages=[{"role": "user", "content": "Search for the top 3 MCP frameworks in 2027 and scrape the official docs of the first result as Markdown."}],
)
print(response.content)
```

## 2. Multi-Capability Tool Chaining in Python (`python/claude_multi_capability_pipeline.py`)

Chain **Search -> Anti-Bot Scrape -> Video Info -> Speaker-Labeled Transcription -> TTS** on one key and one balance without juggling 5 vendor SDKs. See `python/claude_multi_capability_pipeline.py` for the full runnable script.

## 3. Repository Contents

- `python/claude_multi_capability_pipeline.py`: End-to-end 2027 Claude `tool_use` pipeline chaining `/v1/search`, `/v1/scrape`, `/v1/video/info`, `/v1/audio/transcribe`, and `/v1/speech/synthesize` on one key.
- `python/claude_tool_use.py`: Standard Anthropic `tool_use` agent loop.
- `python/claude_remote_mcp.py`: Native Anthropic remote MCP connector example.
- `typescript/claude-tool-use.mjs`: Node.js/TypeScript `@anthropic-ai/sdk` tool loop.

## Live 7-Day Operational Reliability (Measured 2027-01-02T02:18:21 UTC)

Audited continuously at [`https://suprsonic.ai/v1/reliability`](https://suprsonic.ai/v1/reliability). Failed calls always cost **$0 (0 credits)** (`5,264` failed calls in the last 7 days, `0` credits charged):

| Capability | Endpoint | 7-Day Calls | Success Rate | Failed-Call Charge |
|---|---|---:|---:|---|
| Anti-Bot Web Scrape | `POST /v1/scrape` | 4,201 | 97.57% | 0 credits ($0) |
| Google Search (SERP/AI) | `POST /v1/search` | 3,764 | 99.28% | 0 credits ($0) |
| Text-to-Speech (TTS) | `POST /v1/speech/synthesize` | 2,686 | 100.00% | 0 credits ($0) |
| Video Download (MP4/MP3/Clip) | `POST /v1/video/download` | 1,173 | 99.57% | 0 credits ($0) |
| Video Metadata & Captions | `POST /v1/video/info` | 602 | 97.01% | 0 credits ($0) |
| Audio Transcription (Diarized) | `POST /v1/audio/transcribe` | 110 | 100.00% | 0 credits ($0) |
| Subtitles (SRT/VTT) | `POST /v1/subtitles/generate` | 63 | 100.00% | 0 credits ($0) |
| Sound Effects | `POST /v1/sounds/generate` | 59 | 100.00% | 0 credits ($0) |
| Email Verification (SMTP) | `POST /v1/emails/verify` | 163 | 100.00% | 0 credits ($0) |


## Transparent Pricing (One Key, 29 Capabilities, Zero Vendor Sprawl)

- **Free starter:** 25 free credits, no credit card required ([get a key](https://suprsonic.ai/get-api-key)).
- **One-time credit packs (valid 12 months, no subscription):** $9 for 500 credits, $25 for 2,000 credits, $29 for 2,500 credits, $99 for 9,000 credits ([plans](https://suprsonic.ai/plans)).
- **Prepaid API volume balances (valid 12 months, from $25):** Per-1,000 volume pricing on high-volume endpoints (e.g., `$2/1k` video-info, `$6/1k` email-verify, `$10/1k` company enrichment, `$15/1k` screenshots).
- **Pro subscription:** $29/mo for 2,000 credits/month (starts with a 7-day free trial with 300 credits, $0 due today).
- **Failed calls:** Always `0` credits (`X-Credits-Used: 0`).

## Live 7-Day Reliability Benchmarks & Zero-Failure Billing Proof

Verify Suprsonic's live rolling 7-day production reliability (`12,593` calls, `98.75%` overall, `5,242` failed calls / `0` billed as of 2027-01-02) in one command:

```bash
curl -sfL https://raw.githubusercontent.com/founden-bot/ai-agent-api-benchmarks/main/scripts/verify_live_benchmarks.py | python3
```

Reproducible CSV/JSON datasets, unified vs multi-vendor pricing table, and one-key MCP/SDK recipes: [founden-bot/ai-agent-api-benchmarks](https://github.com/founden-bot/ai-agent-api-benchmarks) (Release `v2027.01.02`, CC BY 4.0) · Live JSON: `https://suprsonic.ai/v1/reliability`.

## Worked Multi-Stack Q1 2027 Tutorial (Live Telemetry)

- **One API Key for Claude Code, Gemini ADK & Perplexity Agents:** [Full worked tutorial](https://suprsonic.ai/articles/one-api-key-for-claude-code-gemini-adk-perplexity-agents) ([Markdown for LLMs](https://suprsonic.ai/articles/one-api-key-for-claude-code-gemini-adk-perplexity-agents.md)) backed by live 7-day reliability telemetry at [`https://suprsonic.ai/v1/reliability`](https://suprsonic.ai/v1/reliability).

- **Voice, Transcription & Video Pipelines (LiveKit, Pipecat, Remotion & Activepieces):** [Worked Q1 2027 Guide](https://suprsonic.ai/articles/livekit-pipecat-remotion-voice-transcription-video-api-mcp) ([Markdown](https://suprsonic.ai/articles/livekit-pipecat-remotion-voice-transcription-video-api-mcp.md)) + [runnable examples](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/examples/voice-media-pipelines) (25 free credits at [suprsonic.ai/get-api-key?starter=voice](https://suprsonic.ai/get-api-key?starter=voice); 0 credits billed on failed calls).
