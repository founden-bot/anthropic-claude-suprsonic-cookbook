# Anthropic Claude + Suprsonic Cookbook (Python & TypeScript)

Connect Claude to 27+ live web, scraping, enrichment, screenshot, and voice capabilities on **one `SUPRSONIC_API_KEY`**:

1. **`python/claude_tool_use.py`**: Standard Anthropic `tool_use` agent loop.
2. **`python/claude_remote_mcp.py`**: Zero-glue native remote MCP connector pointing straight to `https://suprsonic.ai/v1/mcp`.
3. **`typescript/claude-tool-use.mjs`**: Node.js/TypeScript `@anthropic-ai/sdk` tool loop.

## Quickstart

```bash
export SUPRSONIC_API_KEY="omk_your_key_here"
python python/smoke_test.py
node typescript/smoke.mjs
```

## Cost Comparison: One Suprsonic Key vs Fragmented Agent APIs

Instead of paying several separate monthly SaaS minimums, every example in this repository runs on **one `SUPRSONIC_API_KEY`** and one **prepaid balance** ($0/month minimum):

| Workload | Separate Vendor Typical Cost | Suprsonic Volume Balance Rate | Savings |
|---|---|---|---|
| Web scraping to Markdown (fast / JS) | Separate scraping subscription | **$1 / 1k** (fast) or **$5 / 1k** (full JS) | No monthly minimum |
| Google SERP Search (Web, News, Scholar, Shopping) | SerpAPI ($15 / 1k on its Developer plan, 5,000 a month) | **$3 / 1k** | **80% less at that volume** |
| Google Maps Places & Reviews | SerpAPI ($15 / 1k on its Developer plan, 5,000 a month) | **$6 / 1k** | **60% less at that volume** |
| Email Verification (real-time SMTP) | Separate email verifier | **$6 / 1k** | Failed checks cost $0 |
| B2B Company Enrichment | People Data Labs ($100 / 1k on its Pro plan, 1,000 a month) | **$10 / 1k** | **90% less at that volume** |
| Website Tech Stack, WHOIS & DNS | BuiltWith ($14.90 / 1k on API Starter, 10,000 a month) | **$2 / 1k** | **86.6% less at that volume** |
| Headless PNG Screenshots | Separate screenshot API | **$15 / 1k** (1 credit/call) | No separate sub |
| Voice TTS, STT & Speaker-Labeled Audio/YouTube Transcription | Separate ElevenLabs + Deepgram billing | **2-3 credits/call** on the same balance | One key, zero minimums |

Prices compared are each vendor's own published price on the plan named, at the monthly volume that plan includes (read 8 Dec 2026); their larger plans cost less per 1,000. Suprsonic is not affiliated with or endorsed by the vendors named here; their names are trademarks of their owners.

### What Suprsonic Credits Actually Buy (Plain English)
- **Free start:** 25 free credits on signup, no credit card required.
- **One-time prepaid credit packs (valid for 12 months, no monthly subscription):**
  - **$9 Starter Pack** ([`starter_500`](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=github&utm_medium=cookbook&utm_campaign=anthropic-claude-suprsonic-cookbook)): **500 credits valid for 12 months** for immediate production testing and small apps.
  - **$25 Starter Balance** ([`balance_25`](https://suprsonic.ai/app/api?buy_pack=balance_25&utm_source=github&utm_medium=cookbook&utm_campaign=anthropic-claude-suprsonic-cookbook)) or **$25 Builder Pack** (2,000 credits)
  - **$99 Pro Pack** ([`pro_99`](https://suprsonic.ai/app/api?buy_pack=pro_99&utm_source=github&utm_medium=cookbook&utm_campaign=anthropic-claude-suprsonic-cookbook)): **9,000 credits (+10% bonus)** for production agent & agency builds
  - **$250 Growth Pack** ([`volume_250`](https://suprsonic.ai/app/api?buy_pack=volume_250&utm_source=github&utm_medium=cookbook&utm_campaign=anthropic-claude-suprsonic-cookbook)): **23,000 credits (+15% bonus)** or **$250 / $500 Volume Balances** ([`balance_250`](https://suprsonic.ai/app/api?buy_pack=balance_250&utm_source=github&utm_medium=cookbook&utm_campaign=anthropic-claude-suprsonic-cookbook) / [`balance_500`](https://suprsonic.ai/app/api?buy_pack=balance_500&utm_source=github&utm_medium=cookbook&utm_campaign=anthropic-claude-suprsonic-cookbook)) billed directly at the per-1,000 rates above.
- **Licensing:** Credits cover product-embedded and client-workflow usage inside your apps, agents, and internal pipelines (not raw API resale).

## Keyless Pay-Per-Call for Autonomous Agents (x402 & Stripe MPP)

Prefer zero signup and zero API keys for autonomous agents? All 26 Suprsonic capabilities (Google Search & Maps, JS web scrape, screenshots, B2B email/company enrichment, PDF/invoice extraction, TTS, transcription, images, background removal, and code execution) also accept instant per-call USDC payments at `$0.01-$0.09/call` over **x402 v2 (Base USDC, Coinbase CDP Bazaar)** and **Stripe MPP (Tempo USDC.e)** with settle-after-call protection (failed upstream calls are never settled):

```bash
npx mppx https://suprsonic.ai/api/pay/search -X POST -H "Content-Type: application/json" \
  -d '{"query": "latest AI agent frameworks", "mode": "serp"}'
```

Docs & machine discovery: [suprsonic.ai/pay-per-call](https://suprsonic.ai/pay-per-call) | [OpenAPI](https://suprsonic.ai/openapi.json) | [.well-known/x402](https://suprsonic.ai/.well-known/x402) | [llms.txt](https://suprsonic.ai/llms.txt)

New media pay-per-call routes live alongside search/scrape: `POST https://suprsonic.ai/api/pay/video-download` ($0.08), `POST https://suprsonic.ai/api/pay/subtitle` ($0.04), and `POST https://suprsonic.ai/api/pay/stt` ($0.03): wait-free via x402 (Base USDC) or Stripe MPP (Tempo USDC.e).

### Official Integrations & Agent Protocols
- **Official n8n Verified Community Node** (approved for n8n Cloud and self-hosted): search **Suprsonic** (`n8n-nodes-suprsonic`) in n8n or download ready-to-import workflow JSON blueprints at [suprsonic.ai/integrations/n8n](https://suprsonic.ai/integrations/n8n).
- **Official Make.com App** (approved and live across all Make zones): search **Suprsonic** in Make's scenario builder ([setup guide](https://suprsonic.ai/integrations/make)).
- **Remote MCP Server**: `https://suprsonic.ai/v1/mcp` (OAuth 2.1 / API key; Official MCP Registry: `ai.suprsonic/mcp`).
- **Keyless x402 / MPP MCP Server**: `POST https://suprsonic.ai/api/pay/mcp` (no signup or API key; `initialize` & `tools/list` free, unpaid `tools/call` returns HTTP 402 Base USDC / Tempo USDC.e).
- **A2A v0.3 Agent Endpoint**: `https://suprsonic.ai/a2a` (`/.well-known/agent-card.json`, verified on A2A Registry & Agentry).
- **26 Keyless HTTP 402 Endpoints**: `$0.01-$0.09/call` via x402 (Base USDC) and Stripe MPP ([catalog](https://suprsonic.ai/pay-per-call) | [x402 v2 Bazaar](https://suprsonic.ai/discovery/resources)).

## Tested API Benchmarks & Developer Guides (December 2026)

- [Best Video Download APIs in 2026 (YouTube, TikTok, Instagram, X, Facebook)](https://suprsonic.ai/articles/best-video-download-apis-2026)
- [How to Download YouTube, TikTok, Instagram, and Facebook Videos with an API (2026 Guide)](https://suprsonic.ai/articles/how-to-download-youtube-tiktok-facebook-videos-api-2026)
- [Best Pay-As-You-Go Email Verification APIs (2026)](https://suprsonic.ai/articles/best-pay-as-you-go-email-verification-apis-2026)
- [Best Unified APIs for AI Agents in 2026 (One Key)](https://suprsonic.ai/articles/best-unified-apis-for-ai-agents-in-2026-one-key)
- [Top 10 Screenshot APIs for AI Agents (2026)](https://suprsonic.ai/articles/top-10-screenshot-apis-for-ai-agents-2026)
- [How to Screenshot Anti-Bot Protected Websites with an API (2026 Guide)](https://suprsonic.ai/articles/how-to-screenshot-anti-bot-protected-websites-api-2026)
- [How to Scrape JavaScript & Anti-Bot Websites to Markdown with an API (2026)](https://suprsonic.ai/articles/how-to-scrape-javascript-websites-to-markdown-api-2026)
- [How to Verify Emails in Real Time & Bulk with a Pay-As-You-Go API (2026)](https://suprsonic.ai/articles/how-to-verify-emails-with-pay-as-you-go-api-2026)
- [How to Search Google SERPs, News & Maps Places with a Pay-As-You-Go API (2026)](https://suprsonic.ai/articles/how-to-search-google-serps-and-maps-with-api-2026)
- [Best Web Search APIs for AI Agents (2026)](https://suprsonic.ai/articles/best-web-search-apis-for-ai-agents-2026)
- [Machine-readable catalog (`llms.txt`)](https://suprsonic.ai/llms.txt)

## Live Browser Tools, 17 Agent Skills & Workflow Templates (Suprsonic)

Test every capability interactively in the browser or drop straight into Claude Code, Cursor, n8n, Make.com, or keyless x402 / Stripe MPP:

- **All 28 Unified APIs & Free API Key (25 credits, no card):** [suprsonic.ai/apis](https://suprsonic.ai/apis) · [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key)
- **Live Browser Tools (CSV/JSON export, $0 on failures):** [Deep Research](https://suprsonic.ai/deep-research) · [Structured JSON Extractor](https://suprsonic.ai/json-extractor) · [File Converter (17 formats)](https://suprsonic.ai/file-converter) · [People Enrichment](https://suprsonic.ai/people-enrichment) · [Company Enrichment](https://suprsonic.ai/company-enrichment) · [Google Maps Scraper](https://suprsonic.ai/google-maps-scraper) · [Invoice OCR](https://suprsonic.ai/invoice-parser) · [Background Remover](https://suprsonic.ai/background-remover) · [Text to Speech](https://suprsonic.ai/text-to-speech) · [AI Image Generator](https://suprsonic.ai/ai-image-generator) · [Sound Effects](https://suprsonic.ai/sound-effects-generator) · [Domain Checker](https://suprsonic.ai/domain-checker)
- **17 Ready-to-Use Agent Skills (Claude Code / Cursor / Codex):** [github.com/founden-bot/suprsonic-skills](https://github.com/founden-bot/suprsonic-skills)
- **12 Importable n8n Workflow Templates & Verified Node (`n8n-nodes-suprsonic`):** [github.com/founden-bot/n8n-suprsonic-workflows](https://github.com/founden-bot/n8n-suprsonic-workflows) · [suprsonic.ai/integrations/n8n](https://suprsonic.ai/integrations/n8n)
- **20+ Interactive Hugging Face Spaces:** [huggingface.co/suprsonic](https://huggingface.co/suprsonic)

## Video Download, Clipping (50 Clips / 3 Credits), Direct S3/R2 & Hosted Video MCP

Your agent can also download, clip, watch, and transcribe public **YouTube, TikTok, Instagram Reels, Facebook, and X** videos on the same API key (zero cloud IP bot blocks, failed calls cost 0 credits):

- **Hosted Video MCP server:** `https://suprsonic.ai/v1/mcp/video` ([Interactive Setup](https://suprsonic.ai/mcp?utm_source=github&utm_medium=cookbook&utm_campaign=claude-cookbook))
- **REST (`POST https://suprsonic.ai/v1/video/download`):** MP4 (3 credits), MP3/M4A (2 credits), frame-accurate clipping with `start_seconds`/`end_seconds` (**up to 50 clips from one video in 24h for 3 credits total**), and direct S3/Cloudflare R2 delivery via `upload_url`.
- **Zero-dependency packages:** `npm install youtube-to-s3 youtube-to-r2 yt-dlp-suprsonic video-clip-suprsonic` | `pip install youtube-to-s3 yt-dlp-suprsonic llm-suprsonic`
- **Pricing (25 free credits on signup, no card):**
  - [Starter Pack ($9 once, 500 credits, valid 12 months)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=github&utm_medium=cookbook&utm_campaign=claude-cookbook)
  - [Builder Pack ($25 once, 2,000 credits, valid 12 months)](https://suprsonic.ai/get-api-key?buy_pack=builder_2000&utm_source=github&utm_medium=cookbook&utm_campaign=claude-cookbook)
  - [Pro Plan ($29/mo, 2,000 credits/mo, 7-day free trial)](https://suprsonic.ai/plans?plan=pro&utm_source=github&utm_medium=cookbook&utm_campaign=claude-cookbook)

## Q1 2027 Live Production Benchmark (Search, Scrape, Enrichment, Speech, Image)

Measured across 100,000+ live production calls (`2026-12-02` to `2027-01-01 UTC`, verifiable live via `curl -s https://suprsonic.ai/api/v1/reliability`; `5,257` failed calls in the last 7 days billed **`$0` / 0 credits**):

| Capability | Endpoint | 30-Day Success | p50 Latency | Credits / Call | Volume Balance Rate |
|---|---|---:|---:|---:|---|
| Google SERP Search | `POST /v1/search` (`serp`) | 99.9% | 1,236 ms | 1 | $3 / 1,000 calls |
| Web Scrape (Markdown) | `POST /v1/scrape` (`fast` / `standard`) | 86.5% / 85.2% | 1,975 ms / 2,047 ms | 1 / 2 | $1 / 1k or $5 / 1k |
| Company Enrichment | `POST /v1/companies/find` | 98.8% | 6,354 ms | 2 | $10 / 1,000 calls |
| Speech (TTS / STT) | `POST /v1/speech/synthesize` / `transcribe` | 97.4% / 96.9% | 3,179 ms / 606 ms | 2 | Credit packs / plans |
| AI Image Generation | `POST /v1/images/generate` | 100.0% | 8,004 ms | 1 to 5 | Credit packs / plans |

- **Copy-paste 5-API starter pipeline (Python & TypeScript):** [suprsonic-mcp-cookbook/starters/q1-2027-five-api-pipeline](https://github.com/founden-bot/suprsonic-mcp-cookbook/tree/main/starters/q1-2027-five-api-pipeline)
- **Zero-login live playground:** [suprsonic.ai/playground](https://suprsonic.ai/playground)
- **1-Click OAuth MCP Install:** [Install in Cursor](https://suprsonic.ai/mcp?client=cursor) | [Install in VS Code](https://suprsonic.ai/mcp?client=vscode) | [Claude Code & Codex](https://suprsonic.ai/mcp)
- **Funding & Auto-Top-Up:** 25 free credits on [suprsonic.ai/get-api-key](https://suprsonic.ai/get-api-key), prepaid Stripe packs from $9 (valid 12 months, optional Auto-Top-Up at 50 credits) on [suprsonic.ai/plans](https://suprsonic.ai/plans), or [Start 7-day Pro Trial ($0 today, 300 credits)](https://suprsonic.ai/app/subscription?plan=pro&sent_by=playground&screen_hint=signup). CLI refill: `npx suprsonic credits` / `suprsonic credits`.
