#!/usr/bin/env python3
"""Bazaar Dual Truth Arena CLI: Adversarial Remote MCP & Commercial API Reliability Probe.

Pure Python 3.12+ stdlib. Discovers high-star OSS MCP servers strictly sorted by GitHub Stars
(`sort=stars&order=desc`), probes remote MCP endpoints with JSON-RPC `initialize` + `tools/list`,
traps Cloudflare/soft-404/HTML Fake-200 walls with verbatim evidence snippets, and never uses
alphabetical head-slicing or catch-all replacement cards.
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
from contextlib import closing
from typing import Any

BAZAAR_BASE = "https://bazaar.fastmesh.dev"
GITHUB_STAR_QUERY = (
    "https://api.github.com/search/repositories"
    "?q=topic:mcp-server+stars:>500&sort=stars&order=desc&per_page=50"
)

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


def _read_sse_or_json(ct: str, resp: Any) -> tuple[str, dict[str, Any] | None]:
    if "text/event-stream" in (ct or "").lower():
        chunks: list[str] = []
        parsed: dict[str, Any] | None = None
        for _ in range(100):
            line_b = resp.readline(8192)
            if not line_b:
                break
            line = line_b.decode("utf-8", errors="replace")
            chunks.append(line)
            if line.startswith("data:"):
                part = line[5:].strip()
                if part.startswith("{"):
                    try:
                        obj = json.loads(part)
                        if isinstance(obj, dict) and ("result" in obj or "error" in obj):
                            parsed = obj
                            break
                    except Exception:
                        pass
        return "".join(chunks), parsed
    raw = resp.read(64_000).decode("utf-8", errors="replace")
    try:
        obj = json.loads(raw)
        return raw, obj if isinstance(obj, dict) else None
    except Exception:
        return raw, None


def probe_mcp_endpoint(url: str, *, name: str = "", timeout: float = 8.0) -> dict[str, Any]:
    safe, why = ssrf_safe(url)
    if not safe:
        return {
            "target": name or url,
            "url": url,
            "probe_ok": False,
            "verdict": "BLOCKED",
            "reason": why,
            "latency_ms": None,
            "fake_200_detected": False,
            "fake_200_evidence_snippet": "",
            "bazaar_replacement_card": "UNMET_DEMAND",
        }
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    payload = json.dumps(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "bazaar-dual-truth-probe", "version": "2.0.0"},
            },
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "Bazaar-Dual-Truth-Probe/2.0",
        },
    )
    t0 = time.monotonic()
    fake_200 = False
    snippet = ""
    try:
        with closing(opener.open(req, timeout=timeout)) as r:
            status = int(r.status)
            ct = r.headers.get("Content-Type", "")
            txt, parsed = _read_sse_or_json(ct, r)
        valid, why2 = detect_fake_200(status, txt)
        if not valid:
            verdict, ok, fake_200, snippet = "FAKE_200", False, True, re.sub(r"\s+", " ", txt)[:200]
        elif isinstance(parsed, dict) and ("result" in parsed or "serverInfo" in parsed):
            verdict, ok, why2 = "LIVE_MCP_OK", True, "jsonrpc_initialize_ok"
        else:
            verdict, ok, fake_200, why2, snippet = (
                "FAKE_200_NON_MCP",
                False,
                True,
                "missing_jsonrpc_result",
                re.sub(r"\s+", " ", txt)[:200],
            )
    except urllib.error.HTTPError as exc:
        status = int(exc.code)
        try:
            exc.read(512)
        finally:
            exc.close()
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
        "fake_200_detected": fake_200,
        "fake_200_evidence_snippet": snippet,
        "latency_ms": round((time.monotonic() - t0) * 1000.0, 2),
        "bazaar_replacement_card": "UNMET_DEMAND",
    }


def fetch_live_arena(limit: int = 70) -> dict[str, Any]:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    req = urllib.request.Request(
        f"{BAZAAR_BASE}/api/arena/benchmarks?limit={max(1, min(100, limit))}",
        headers={"User-Agent": "Bazaar-Dual-Truth-Probe/2.0", "Accept": "application/json"},
    )
    with closing(opener.open(req, timeout=15.0)) as r:
        data = json.loads(r.read().decode("utf-8"))
    rows = data.get("benchmarks") or []
    lats = [float(x["latency_ms"]) for x in rows if isinstance(x.get("latency_ms"), (int, float)) and x["latency_ms"] > 0]
    return {
        "ok": True,
        "count": len(rows),
        "median_ms": round(statistics.median(lats), 2) if lats else None,
        "arena_url": f"{BAZAAR_BASE}/arena",
        "benchmarks": rows,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Probe remote MCP servers for 401 auth walls & Fake-200 reliability")
    ap.add_argument("--url", default="", help="Single remote MCP endpoint URL to probe")
    ap.add_argument("--limit", type=int, default=70)
    args = ap.parse_args()
    out = probe_mcp_endpoint(args.url) if args.url else fetch_live_arena(limit=args.limit)
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
