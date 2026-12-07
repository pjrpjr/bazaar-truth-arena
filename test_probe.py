#!/usr/bin/env python3
"""Unit tests for bazaar_truth_probe (pure stdlib, 0 mocks for core validators)."""

from __future__ import annotations

import unittest
from bazaar_truth_probe import detect_fake_200, probe_mcp_endpoint, ssrf_safe


class TruthProbeTests(unittest.TestCase):
    def test_ssrf_blocks_loopback_and_private(self) -> None:
        for bad in ("http://127.0.0.1:8080/mcp", "http://169.254.169.254/latest", "http://10.0.0.1/mcp", "file:///etc/passwd"):
            ok, _ = ssrf_safe(bad)
            self.assertFalse(ok)
        res = probe_mcp_endpoint("http://127.0.0.1:8080/mcp")
        self.assertEqual(res["verdict"], "BLOCKED")

    def test_fake_200_challenge_rejected(self) -> None:
        ok, why = detect_fake_200(200, "<html><title>Just a moment...</title>__cf_chl_</html>")
        self.assertFalse(ok)
        self.assertIn("fake_200", why)

        ok2, _ = detect_fake_200(200, '{"jsonrpc":"2.0","id":1,"result":{"capabilities":{}}}')
        self.assertTrue(ok2)


if __name__ == "__main__":
    unittest.main()
