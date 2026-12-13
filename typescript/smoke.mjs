#!/usr/bin/env node
// Live smoke test for Suprsonic API and hosted MCP server.
const BASE_URL = (process.env.SUPRSONIC_BASE_URL || "https://suprsonic.ai").replace(/\/$/, "");
const API_KEY = (process.env.SUPRSONIC_API_KEY || "").trim();

async function checkMcpToolsList() {
  const res = await fetch(`${BASE_URL}/v1/mcp`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
      "User-Agent": "anthropic-claude-suprsonic-cookbook/0.1.0",
      ...(API_KEY ? { Authorization: `Bearer ${API_KEY}` } : {}),
    },
    body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/list", params: {} }),
  });
  if (!res.ok) throw new Error(`MCP tools/list HTTP ${res.status}`);
  const text = await res.text();
  if (!text.includes("search") || !text.includes("scrape")) {
    throw new Error("MCP tools/list did not advertise search/scrape tools");
  }
  console.log("[PASS] Hosted MCP /v1/mcp tools/list live");
}

async function checkAuthenticatedCalls() {
  if (!API_KEY) {
    console.log("[INFO] Set SUPRSONIC_API_KEY to also run live /v1/search and /v1/scrape smoke checks.");
    return;
  }
  const headers = {
    Authorization: `Bearer ${API_KEY}`,
    "Content-Type": "application/json",
    "User-Agent": "anthropic-claude-suprsonic-cookbook/0.1.0",
  };
  for (const [name, path, body] of [
    ["search", "/v1/search", { query: "Suprsonic unified agent API", mode: "serp", num_results: 3 }],
    ["scrape", "/v1/scrape", { url: "https://example.com", mode: "fast", output: "markdown" }],
  ]) {
    const r = await fetch(`${BASE_URL}${path}`, { method: "POST", headers, body: JSON.stringify(body) });
    if (!r.ok) throw new Error(`${name} HTTP ${r.status}`);
    const data = await r.json();
    if (!data.success) throw new Error(`${name} failed: ${JSON.stringify(data).slice(0, 200)}`);
    console.log(`[PASS] ${name} (${path}) -> ${data.metadata?.response_time_ms} ms, ${data.credits_used} credits`);
  }
}

await checkMcpToolsList();
await checkAuthenticatedCalls();
console.log("Smoke checks complete.");
