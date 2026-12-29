# Chain Multiple AI Agent Capabilities on One Suprsonic API Key

One `SUPRSONIC_API_KEY` and credit balance authenticates all 29 Suprsonic capabilities (video download, transcription, subtitles, text-to-speech, image generation, Google SERP, anti-bot Markdown scraping, screenshots, company enrichment, email verification, and site intelligence).

- **Start free:** 25 welcome credits on email confirmation (no credit card required), or test live with zero login at https://suprsonic.ai/playground.
- **Pay once, valid for 12 months:** $9 Starter Pack (500 credits, $0.018/credit), $29 Developer Pack (2,500 credits, $0.0116/credit), or prepaid volume balances from $25 ($1 to $10 per 1,000 calls).
- **Zero failed-call billing (verified live):** Failed calls return `credits_used: 0` and HTTP header `X-Credits-Used: 0`. Inspect the live 7-day call-log audit anytime at https://suprsonic.ai/v1/reliability (`failed_call_billing`).

## Transparent Per-Call Pricing

| Capability | Endpoint | Credits / call | $29 Pack / call | $9 Pack / call | Prepaid Volume Balance | Failed Calls |
| --- | --- | --- | --- | --- | --- | --- |
| Video Download | `POST /v1/video/download` | 2 to 3 cr | from $0.023 | from $0.036 | Credit packs | $0 |
| Transcription | `POST /v1/audio/transcribe` | 3 cr | $0.035 | $0.054 | Credit packs | $0 |
| Subtitles (SRT/VTT) | `POST /v1/subtitles/generate` | 2 cr | $0.023 | $0.036 | Credit packs | $0 |
| Video Watch (Frames + Transcript) | `POST /v1/video/watch` | 5 cr | $0.058 | $0.090 | Credit packs | $0 |
| Text-to-Speech (TTS) | `POST /v1/speech/synthesize` | 2 cr | $0.023 | $0.036 | Credit packs | $0 |
| Image Generation | `POST /v1/images/generate` | 1 cr | $0.012 | $0.018 | Credit packs | $0 |
| Google SERP Search | `POST /v1/search` | 1 cr (SERP) | $0.012 | $0.018 | $0.003/call ($3/1k) | $0 |
| Anti-Bot Web Scrape | `POST /v1/scrape` | 1 to 2 cr | from $0.012 | from $0.018 | $0.001-$0.005/call ($1-$5/1k) | $0 |
| Website Screenshot | `POST /v1/screenshots/capture` | 1 cr | $0.012 | $0.018 | $0.015/call ($15/1k) | $0 |
| Company Enrichment | `POST /v1/companies/find` | 3 cr | $0.035 | $0.054 | $0.010/call ($10/1k) | $0 |
| Email Verification | `POST /v1/emails/verify` | 1 cr | $0.012 | $0.018 | $0.006/call ($6/1k) | $0 |
| Site Tech Stack & WHOIS | `POST /v1/sites/intel` | 2 cr | $0.023 | $0.036 | $0.002/call ($2/1k) | $0 |

## Connect Outside ChatGPT (Claude, Cursor, Windsurf, Gemini)

### Claude Code (1 command, all 29 tools)
```bash
claude mcp add --transport http suprsonic https://suprsonic.ai/v1/mcp
```

### Claude Desktop, Cursor, Windsurf, or Cline (`.mcp.json`)
```json
{
  "mcpServers": {
    "suprsonic": {
      "url": "https://suprsonic.ai/v1/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_SUPRSONIC_API_KEY"
      }
    }
  }
}
```

### Gemini & Google ADK (Python)
```bash
pip install google-adk-suprsonic
export SUPRSONIC_API_KEY="omk_your_key"
```
Full Gemini CLI guide: https://suprsonic.ai/integrations/gemini-cli

## Runnable 2-Step Chains on One API Key

### Chain 1: Video Download -> Speaker-Labeled Transcription (Python)
```python
import os
import requests

API_KEY = os.environ["SUPRSONIC_API_KEY"]
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
VIDEO_URL = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Step 1: Download video (2-3 credits; 0 credits if failed)
step1 = requests.post(
    "https://suprsonic.ai/v1/video/download",
    headers=HEADERS,
    json={"url": VIDEO_URL, "format": "mp4", "quality": "720"},
    timeout=120,
).json()
assert step1.get("success"), f"Step 1 failed (0 credits billed): {step1.get('error')}"

# Step 2: Transcribe the exact same URL on the same key and balance (3 credits)
step2 = requests.post(
    "https://suprsonic.ai/v1/audio/transcribe",
    headers=HEADERS,
    json={"audio_url": VIDEO_URL, "speaker_labels": True},
    timeout=120,
).json()
assert step2.get("success"), f"Step 2 failed (0 credits billed): {step2.get('error')}"
print({"step1_credits": step1["credits_used"], "step2_credits": step2["credits_used"], "text": step2["data"].get("text", "")[:200]})
```

### Chain 2: Google SERP -> Anti-Bot Markdown Scrape -> Audio Briefing (TypeScript)
```typescript
const apiKey = process.env.SUPRSONIC_API_KEY!;
const headers = { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json" };

// Step 1: Google SERP ($3/1k on prepaid balance, 1 cr on packs)
const searchRes = await fetch("https://suprsonic.ai/v1/search", {
  method: "POST",
  headers,
  body: JSON.stringify({ query: "Model Context Protocol specification", mode: "serp", vertical: "web" }),
});
const search = await searchRes.json();
if (!search.success) throw new Error(`Search failed (0 credits billed): ${search.error?.detail}`);

const topUrl = search.data.organic_results[0].url;

// Step 2: Anti-bot Markdown scrape ($1-$5/1k on balance, 1-2 cr on packs)
const scrapeRes = await fetch("https://suprsonic.ai/v1/scrape", {
  method: "POST",
  headers,
  body: JSON.stringify({ url: topUrl, mode: "standard", output: "markdown", main_content_only: true }),
});
const page = await scrapeRes.json();
if (!page.success) throw new Error(`Scrape failed (0 credits billed): ${page.error?.detail}`);

// Step 3: Optional voice briefing on the exact same key (2 cr)
const ttsRes = await fetch("https://suprsonic.ai/v1/speech/synthesize", {
  method: "POST",
  headers,
  body: JSON.stringify({ text: String(page.data.content).slice(0, 220), voice_model: "aura-2-thalia-en" }),
});
const tts = await ttsRes.json();
console.log({ topUrl, scrapeCredits: page.credits_used, ttsCredits: tts.credits_used });
```

## Live References
- Interactive zero-login playground: https://suprsonic.ai/playground
- Live 7-day reliability & zero-failed-call audit: https://suprsonic.ai/v1/reliability
- Machine-readable facts & pricing JSON: https://suprsonic.ai/facts.json
- Developer briefs: https://suprsonic.ai/briefs/claude | https://suprsonic.ai/briefs/gemini | https://suprsonic.ai/briefs/perplexity
