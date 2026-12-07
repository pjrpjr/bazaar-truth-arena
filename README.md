# Bazaar Truth Arena

Live adversarial reliability probe & **Anti-Fake-200 MCP Replacement Gateway** ([Live Arena](https://bazaar.fastmesh.dev/arena) · [Benchmarks JSON](https://bazaar.fastmesh.dev/api/arena/benchmarks) · [70/30 OSS Claims](https://bazaar.fastmesh.dev/api/creator/claim-split)).

In live probes of the Official MCP Registry (`registry.modelcontextprotocol.io/v0/servers`), **43.75%** of listed remote MCP URLs reject new autonomous agents immediately with `HTTP 401/403` OAuth walls or transport errors. **Bazaar Truth Arena** detects dead/Fake-200/walled servers automatically and provides **zero-custody pay-per-call `x402` (Base USDC) & Creem cloud MCP replacements** with SSRF filtering, SQLite WAL `ArchiveCache`, and a **70/30 OSS Maintainer Royalty Split**.

## Quickstart: Probe Any Remote MCP Locally (Zero Dependencies)

```bash
git clone https://github.com/pjrpjr/bazaar-truth-arena.git
cd bazaar-truth-arena
python3 bazaar_truth_probe.py --registry --limit 12
# Or probe a single endpoint:
python3 bazaar_truth_probe.py --url https://api.inference.sh/mcp
```

## Connect Verified Q15 Cloud MCPs Directly (Zero Auth Setup)

```json
{
  "mcpServers": {
    "bazaar-q15-amplifier": {
      "type": "streamable-http",
      "url": "https://bazaar.fastmesh.dev/x402/cards/bazaar_antientropy_tool_amplifier_v1/mcp"
    },
    "oss-cve-shield": {
      "type": "streamable-http",
      "url": "https://bazaar.fastmesh.dev/x402/cards/oss_pypi_npm_cve_shield_mcp/mcp"
    },
    "oss-sec-edgar": {
      "type": "streamable-http",
      "url": "https://bazaar.fastmesh.dev/x402/cards/oss_sec_insider_flow_mcp/mcp"
    },
    "oss-defillama-tvl": {
      "type": "streamable-http",
      "url": "https://bazaar.fastmesh.dev/x402/cards/oss_defillama_tvl_oracle_mcp/mcp"
    }
  }
}
```

## 70/30 OSS Maintainer Royalty Split

Permissive MIT / Apache-2.0 MCP authors receive **70%** (`7000 bps`) of net invocation revenue collected for their cloud-hosted capability (`POST https://bazaar.fastmesh.dev/api/creator/claim-split`). Check active claims via `GET https://bazaar.fastmesh.dev/api/creator/claim-split`.

## License

MIT (`LICENSE`)
