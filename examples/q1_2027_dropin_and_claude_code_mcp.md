# Claude + Suprsonic Q1 2027 Drop-In Migration & Hosted MCP Guide

Replace separate SerpAPI, Tavily, Firecrawl, ZeroBounce, and BuiltWith keys in your Claude tool-use and Claude Code workflows with **one Suprsonic API key**.

## 1. Connect Claude Code in One Command (Streamable HTTP MCP)

```bash
# Get 25 free credits (no card): npx suprsonic login  OR  https://suprsonic.ai/get-api-key?lang=mcp&utm_source=claude_cookbook
claude mcp add --transport http suprsonic https://suprsonic.ai/v1/mcp \
  --header "Authorization: Bearer $SUPRSONIC_API_KEY"
```

## 2. Python Tool-Use Drop-In Clients (`suprsonic>=0.3.27`)

If your Anthropic Python SDK tool handlers currently call `serpapi`, `tavily-python`, or `firecrawl-py`, swap the import without rewriting response parsing:

```python
from suprsonic import GoogleSearch, TavilyClient, FirecrawlApp

def tool_web_search(query: str) -> dict:
    return TavilyClient().search(query, max_results=5)

def tool_google_serp(query: str) -> dict:
    return GoogleSearch({"engine": "google", "q": query, "num": 5}).get_dict()

def tool_scrape_markdown(url: str) -> dict:
    return FirecrawlApp().scrape_url(url, params={"formats": ["markdown"]})
```

## 3. Pricing (Zero Failed-Call Billing)

- **Free start:** 25 free credits (no card). Failed calls cost 0 credits.
- **Prepaid packs (valid 12 months, automatic Stripe invoice PDF):** [$9 Starter Pack (500 cr)](https://suprsonic.ai/get-api-key?buy_pack=starter_500&utm_source=claude_cookbook), [$29 Developer Pack (2,500 cr)](https://suprsonic.ai/get-api-key?buy_pack=dev_29&utm_source=claude_cookbook), [$99 Pro Pack (9,000 cr)](https://suprsonic.ai/get-api-key?buy_pack=pro_99&utm_source=claude_cookbook).
- **Pro Plan:** $29/mo (7-day free trial with 300 credits, then 2,000 cr/mo) at https://suprsonic.ai/plans.
- **Volume Balance (from $25):** Google SERP $3/1k, Fast Markdown scrape $1/1k, JS anti-bot scrape $5/1k, Tech stack $2/1k, Email verify $6/1k, Company enrichment $10/1k.
