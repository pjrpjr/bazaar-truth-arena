# Bazaar Dual Truth Arena

Live adversarial reliability & pricing telemetry across the **Top 50 GitHub-Star OSS MCP Servers** (`sort=stars&order=desc`) and **Top 20 High-Price Commercial Agent APIs/SaaS** ([Live GitHub Pages Dashboard](https://pjrpjr.github.io/bazaar-truth-arena/) · [Live Arena on Causal Bazaar](https://bazaar.fastmesh.dev/arena) · [Benchmarks JSON API](https://bazaar.fastmesh.dev/api/arena/benchmarks?limit=80) · [70/30 OSS Claims](https://bazaar.fastmesh.dev/api/creator/claim-split)).

**Latest Live US-Egress Sweep (`2026-12-07T22:50:35Z`):**
- **Track A — Top 50 GitHub-Star OSS MCPs** (`3,920★` – `92,633★`, `19` unique starting letters, max letter share `14.0%` — zero alphabetical head-slicing): **6** remote live OK (`initialize` + `tools/list` + safe read-only `tools/call`), **6** remote `401/403` auth-walled, **1** Fake-200 trapped with verbatim evidence, **35** unhosted stdio/local-only (**4** verified via live `uvx`/`npx` stdio handshakes).
- **Track B — Top 20 High-Price Commercial APIs/SaaS**: **4** live-probed OK (Vault / public MCP), **1** Fake-200 trapped, **15** honestly disclosed as `BLOCKED_BY_API_PAYWALL` (`latency_ms=null`, grouped Gate `G-43`), with **9** per-unit and **10** monthly prices parsed straight from live vendor pricing pages (`null` whenever unavailable — zero synthetic numbers).
- **Strict 1:1 Replacement Coverage**: **7** verified 1:1 live Bazaar cards · **63** honest `UNMET_DEMAND` backlog items (zero catch-all unrelated fallbacks).

## Track A Snapshot (Top 10 of 50 Star-Ranked OSS MCPs)

| # | OSS MCP Repo | Stars | Availability | Live Verdict | Tools | Latency | 1:1 Bazaar Card |
|---:|---|---:|---|---|---:|---:|---|
| 1 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92,633 | `unhosted_stdio_only` | `UNHOSTED_STDIO_HANDSHAKE_OK` (HTTP 200) | 3 | 1644.94 ms | `UNMET_DEMAND` |
| 2 | [upstash/context7](https://github.com/upstash/context7) | 66,053 | `remote_live` | `LIVE_MCP_SSE_OK` (HTTP 200) | 2 | 232.67 ms | `UNMET_DEMAND` |
| 3 | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | 61,739 | `unhosted_stdio_only` | `UNHOSTED_STDIO_HANDSHAKE_OK` (HTTP 200) | 33 | 2217.47 ms | `UNMET_DEMAND` |
| 4 | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 49,757 | `unhosted_source_only` | `UNHOSTED_SOURCE_ONLY` (HTTP 0) | — | — | `UNMET_DEMAND` |
| 5 | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | 40,693 | `unhosted_stdio_only` | `UNHOSTED_STDIO_HANDSHAKE_OK` (HTTP 200) | 25 | 4598.56 ms | `UNMET_DEMAND` |
| 6 | [github/github-mcp-server](https://github.com/github/github-mcp-server) | 35,054 | `remote_auth_walled` | `AUTH_WALLED` (HTTP 401) | — | 405.22 ms | `UNMET_DEMAND` |
| 7 | [oraios/serena](https://github.com/oraios/serena) | 32,039 | `unhosted_stdio_only` | `UNHOSTED_STDIO_REQUIRES_LOCAL_ENV` (HTTP 200) | — | 2989.76 ms | `UNMET_DEMAND` |
| 8 | [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) | 23,354 | `unhosted_stdio_only` | `UNHOSTED_STDIO_HANDSHAKE_OK` (HTTP 200) | 7 | 3177.15 ms | `UNMET_DEMAND` |
| 9 | [apify/apify-mcp-server](https://github.com/apify/apify-mcp-server) | 19,701 | `remote_auth_walled` | `AUTH_WALLED` (HTTP 401) | — | 241.14 ms | `UNMET_DEMAND` |
| 10 | [xpzouying/xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp) | 17,554 | `unhosted_stdio_only` | `UNHOSTED_STDIO_REQUIRES_LOCAL_ENV` (HTTP 200) | — | 14751.12 ms | `UNMET_DEMAND` |

Full 50-server telemetry: [`arena_data.json`](./arena_data.json) · [Interactive Dashboard](https://pjrpjr.github.io/bazaar-truth-arena/).

## Track B — Top 20 High-Price Commercial APIs / SaaS

| # | Vendor | Category | Live Verdict | Latency | Live Public Pricing | 1:1 Bazaar Card |
|---:|---|---|---|---:|---|---|
| 1 | **Firecrawl** | `web_scraping_markdown` | `LIVE_COMMERCIAL_API_OK` (HTTP 200) | 628.08 ms | [$16.0/mo](https://www.firecrawl.dev/pricing) | `UNMET_DEMAND` |
| 2 | **Apify** | `web_scraping_actors` | `LIVE_COMMERCIAL_MCP_OK` (HTTP 200) | 648.12 ms | [$0.0025/unit · $5.0/mo](https://apify.com/pricing) | `UNMET_DEMAND` |
| 3 | **Apollo** | `b2b_people_enrichment` | `BLOCKED_BY_API_PAYWALL` (HTTP 422) | `null` | [`null`](https://www.apollo.io/pricing) | `bazaar_people_verified_outreach_v2` |
| 4 | **Exa** | `neural_web_search` | `LIVE_COMMERCIAL_MCP_OK` (HTTP 200) | 206.26 ms | [$0.004/unit](https://exa.ai/pricing) | `UNMET_DEMAND` |
| 5 | **Jina** | `web_reader_markdown` | `FAKE_200_BOT_WALL_IN_READER` (HTTP 200) | 17196.27 ms | [`null`](https://jina.ai/reader/) | `UNMET_DEMAND` |
| 6 | **Brave Search** | `web_search_serp` | `BLOCKED_BY_API_PAYWALL` (HTTP 422) | `null` | [$0.018/unit](https://brave.com/search/api/) | `UNMET_DEMAND` |
| 7 | **Perplexity** | `llm_search_inference` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$0.0025/unit](https://docs.perplexity.ai/getting-started/pricing) | `iron_router_live_proxy_actuator_v2` |
| 8 | **BrightData** | `residential_proxy_unlocker` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$0.001/unit · $1500.0/mo](https://brightdata.com/pricing) | `UNMET_DEMAND` |
| 9 | **Tavily** | `agent_web_search` | `LIVE_COMMERCIAL_API_OK` (HTTP 200) | 130.76 ms | [$0.008/unit](https://docs.tavily.com/documentation/api-credits) | `UNMET_DEMAND` |
| 10 | **SerpAPI** | `serp_scraping` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$25.0/mo](https://serpapi.com/pricing) | `UNMET_DEMAND` |
| 11 | **Serper** | `google_serp_api` | `BLOCKED_BY_API_PAYWALL` (HTTP 403) | `null` | [`null`](https://serper.dev/) | `UNMET_DEMAND` |
| 12 | **ScraperAPI** | `proxy_scraping_api` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [`null`](https://www.scraperapi.com/pricing/) | `UNMET_DEMAND` |
| 13 | **ScrapingBee** | `headless_scraping_api` | `BLOCKED_BY_API_PAYWALL` (HTTP 400) | `null` | [$19.0/mo](https://www.scrapingbee.com/pricing/) | `UNMET_DEMAND` |
| 14 | **Browserless** | `headless_browser_cloud` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$0.002/unit · $25.0/mo](https://www.browserless.io/pricing) | `UNMET_DEMAND` |
| 15 | **ZenRows** | `antibot_scraping_api` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$16.0/mo](https://www.zenrows.com/pricing) | `UNMET_DEMAND` |
| 16 | **Diffbot** | `structured_web_extraction` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$0.001/unit · $299.0/mo](https://www.diffbot.com/pricing/) | `UNMET_DEMAND` |
| 17 | **Hunter.io** | `email_verification_enrichment` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [`null`](https://hunter.io/pricing) | `auth_email_deliverability_mx_spf_dmarc_disposable_verifier` |
| 18 | **Oxylabs** | `enterprise_proxy_scraper` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$0.001/unit · $15.0/mo](https://oxylabs.io/pricing) | `UNMET_DEMAND` |
| 19 | **Clearbit** | `b2b_company_enrichment` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [`null`](https://www.hubspot.com/pricing/marketing/breeze-intelligence) | `bazaar_people_outcome_v1` |
| 20 | **Clay** | `b2b_waterfall_enrichment` | `BLOCKED_BY_API_PAYWALL` (HTTP 401) | `null` | [$54.0/mo](https://www.clay.com/pricing) | `bazaar_people_verified_outreach_v2` |

## Quickstart CLI (Zero Dependencies)

```bash
git clone https://github.com/pjrpjr/bazaar-truth-arena.git
cd bazaar-truth-arena
# Probe any remote MCP endpoint (SSE + JSON-RPC + Fake-200 detection):
python3 bazaar_truth_probe.py --url https://mcp.context7.com/mcp
# Fetch live Dual Truth Arena benchmarks from Causal Bazaar:
python3 bazaar_truth_probe.py --limit 70
```

## 70/30 OSS Maintainer Royalty Split

Permissive MIT / Apache-2.0 MCP authors receive **70%** (`7000 bps`) of net invocation revenue collected for their cloud-hosted capability (`GET https://bazaar.fastmesh.dev/api/creator/claim-split`).

## License

MIT (`LICENSE`)
