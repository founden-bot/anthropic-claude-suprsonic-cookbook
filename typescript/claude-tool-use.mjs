// Anthropic TypeScript SDK + Suprsonic tool_use runner
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();
const suprsonicKey = (process.env.SUPRSONIC_API_KEY || "").trim();
if (!suprsonicKey) {
  console.error("Set SUPRSONIC_API_KEY (25 free credits: https://suprsonic.ai/get-api-key)");
  process.exit(1);
}

async function runSuprsonic(path, body) {
  const res = await fetch(`https://suprsonic.ai${path}`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${suprsonicKey}`,
      "Content-Type": "application/json",
      "User-Agent": "anthropic-claude-suprsonic-cookbook/0.1.0",
    },
    body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const data = await res.json();
  return JSON.stringify(data.data).slice(0, 6000);
}

const tools = [
  {
    name: "suprsonic_search",
    description: "Search Google Web, News, or Maps ($3/1k SERP).",
    input_schema: {
      type: "object",
      properties: { query: { type: "string" }, mode: { type: "string" } },
      required: ["query"],
    },
  },
];

const messages = [
  { role: "user", content: process.argv.slice(2).join(" ") || "Search for Suprsonic API drop-in endpoints." },
];

for (let i = 0; i < 4; i++) {
  const resp = await client.messages.create({
    model: process.env.ANTHROPIC_MODEL || "claude-sonnet-4-5",
    max_tokens: 1024,
    tools,
    messages,
  });
  const calls = resp.content.filter((b) => b.type === "tool_use");
  if (!calls.length) {
    console.log(resp.content.filter((b) => b.type === "text").map((b) => b.text).join("\n"));
    break;
  }
  messages.push({ role: "assistant", content: resp.content });
  const results = [];
  for (const c of calls) {
    results.push({
      type: "tool_result",
      tool_use_id: c.id,
      content: await runSuprsonic("/v1/search", c.input),
    });
  }
  messages.push({ role: "user", content: results });
}
