#!/usr/bin/env python3
"""Bazaar Truth Arena CLI: Adversarial Remote MCP & API Reliability Probe.

Pure Python 3.12+ stdlib. Probes remote MCP endpoints with JSON-RPC `initialize`,
traps Cloudflare/soft-404 Fake-200 walls, measures latency, and pairs degraded
targets with hosted pay-per-call Q15 x402 endpoints on Causal Bazaar.
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import re
import socket
import statistics
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import closing
from typing import Any

BAZAAR_BASE = "https://bazaar.fastmesh.dev"
REGISTRY_URL = "https://registry.modelcontextprotocol.io/v0/servers?limit=25"

FAKE_200_PATTERNS = (
    re.compile(r"just\s+a\s+moment\.\.\.", re.I),
    re.compile(r"__cf_chl_", re.I),
    re.compile(r"cf-turnstile", re.I),
    re.compile(r"verify\s+you\s+are\s+human", re.I),
    re.compile(r"<title>\s*(?:404|page\s+not\s+found)\b", re.I),
)


def _is_blocked_ip(raw: str) -> bool:
    try:
        addr = ipaddress.ip_address(raw.split("%", 1)[0].strip("[]"))
    except ValueError:
        return True
    return addr.is_private or addr.is_loopback or addr.is_link_local or addr.is_multicast or addr.is_reserved


def ssrf_safe(url: str) -> tuple[bool, str]:
    parsed = urllib.parse.urlparse((url or "").strip())
    if parsed.scheme.lower() not in ("http", "https"):
        return False, "invalid_scheme"
    host = (parsed.hostname or "").strip().lower()
    if not host or host in ("localhost", "localhost.localdomain") or host.endswith((".local", ".internal")):
        return False, "blocked_local_host"
    try:
        ipaddress.ip_address(host.strip("[]"))
        return (False, "blocked_ip") if _is_blocked_ip(host) else (True, "ok")
    except ValueError:
        pass
    try:
        infos = socket.getaddrinfo(host, parsed.port or (443 if parsed.scheme == "https" else 80), type=socket.SOCK_STREAM)
    except OSError as exc:
        return False, f"dns_error:{exc}"
    for info in infos:
        if _is_blocked_ip(info[4][0]):
            return False, f"blocked_resolved:{info[4][0]}"
    return (True, "ok") if infos else (False, "dns_empty")


def detect_fake_200(status: int, body_text: str) -> tuple[bool, str]:
    if not (200 <= status < 300):
        return False, f"http_{status}"
    txt = (body_text or "").strip()
    if len(txt) < 2:
        return False, "empty_payload"
    for pat in FAKE_200_PATTERNS:
        if pat.search(txt[:4096]):
            return False, "fake_200_challenge_or_soft404"
    return True, "ok"


def probe_mcp_endpoint(url: str, *, name: str = "", timeout: float = 8.0) -> dict[str, Any]:
    safe, why = ssrf_safe(url)
    if not safe:
        return {"target": name or url, "url": url, "probe_ok": False, "verdict": "BLOCKED", "reason": why, "latency_ms": 0.0}
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "bazaar-truth-probe", "version": "1.0.0"}},
    }).encode("utf-8")
    req = urllib.request.Request(url, data=payload, method="POST", headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": "Bazaar-Truth-Probe/1.0"})
    t0 = time.monotonic()
    try:
        with closing(opener.open(req, timeout=timeout)) as r:
            status = int(r.status)
            txt = r.read(64_000).decode("utf-8", errors="replace")
        valid, why2 = detect_fake_200(status, txt)
        if not valid:
            verdict, ok = "FAKE_200", False
        elif "result" in txt or "serverInfo" in txt or "capabilities" in txt:
            verdict, ok, why2 = "LIVE_MCP_OK", True, "jsonrpc_initialize_ok"
        else:
            verdict, ok, why2 = "NON_MCP_200", False, "missing_jsonrpc_result"
    except urllib.error.HTTPError as exc:
        status = int(exc.code)
        verdict = "AUTH_WALLED" if status in (401, 403) else f"HTTP_{status}"
        ok, why2 = False, f"http_{status}"
    except Exception as exc:
        status, verdict, ok, why2 = 0, "TRANSPORT_FAIL", False, str(exc)[:120]
    return {
        "target": name or url,
        "url": url,
        "probe_ok": ok,
        "http_status": status,
        "verdict": verdict,
        "reason": why2,
        "latency_ms": round((time.monotonic() - t0) * 1000.0, 2),
        "bazaar_q15_gateway": f"{BAZAAR_BASE}/x402/cards/bazaar_antientropy_tool_amplifier_v1/mcp",
    }


def probe_registry(limit: int = 12) -> dict[str, Any]:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with closing(opener.open(REGISTRY_URL, timeout=15.0)) as r:
        data = json.loads(r.read().decode("utf-8"))
    targets: list[tuple[str, str]] = []
    seen: set[str] = set()
    for row in data.get("servers") or []:
        srv = row.get("server") or {}
        for rem in srv.get("remotes") or []:
            u = str((rem or {}).get("url") or "").strip()
            if u and u not in seen:
                seen.add(u)
                targets.append((str(srv.get("name") or u), u))
                break
        if len(targets) >= limit:
            break
    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = [pool.submit(probe_mcp_endpoint, u, name=n) for n, u in targets]
        for f in as_completed(futs):
            results.append(f.result())
    lats = [x["latency_ms"] for x in results if x["latency_ms"] > 0]
    return {
        "ok": True,
        "probed": len(results),
        "live_ok": sum(1 for x in results if x["probe_ok"]),
        "auth_walled": sum(1 for x in results if x["verdict"] == "AUTH_WALLED"),
        "median_ms": round(statistics.median(lats), 2) if lats else 0.0,
        "arena_url": f"{BAZAAR_BASE}/arena",
        "results": results,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Probe remote MCP servers for 401 auth walls & Fake-200 reliability")
    ap.add_argument("--url", default="", help="Single remote MCP endpoint URL to probe")
    ap.add_argument("--registry", action="store_true", help="Sample & probe Official MCP Registry remote servers")
    ap.add_argument("--limit", type=int, default=12)
    args = ap.parse_args()
    out = probe_mcp_endpoint(args.url) if args.url else probe_registry(limit=args.limit)
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
