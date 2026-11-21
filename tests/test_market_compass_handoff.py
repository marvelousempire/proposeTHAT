"""No-network unit tests for the explicit proposeTHAT -> Market Compass bridge."""
import io
import json
import unittest
from unittest.mock import Mock

from tools.submit_market_compass import deliver, local_base, prepare


class _Response(io.BytesIO):
    def __enter__(self):
        return self
    def __exit__(self, *args):
        self.close()


class MarketCompassHandoffTests(unittest.TestCase):
    def test_router_understands_owner_improvement(self):
        payload = prepare("proposeTHAT Market Compass improve our daily work",
                          "Market Compass", "Find a measurable improvement")
        self.assertEqual(payload["mode"], "owner-improvement")

    def test_outside_trading_intake(self):
        payload = prepare("Compare this trading bot with Market Compass",
                          "Outside trading bot", "Verify its source and compare both directions",
                          source_url="https://example.com/bot")
        self.assertEqual(payload["mode"], "outside-trading-source")

    def test_unrelated_request_cannot_be_misrouted(self):
        with self.assertRaises(ValueError):
            prepare("ComfyUI Photoshoot", "Studio", "Investigate image workflow")

    def test_target_never_points_to_the_internet(self):
        for target in (
            "https://example.com", "http://example.com", "https://127.0.0.1:8000",
            "http://127.0.0.1:8000@evil.com", "http://127.0.0.1:8000/outside",
        ):
            with self.subTest(target=target):
                with self.assertRaises(ValueError):
                    local_base(target)
        self.assertEqual(local_base("http://market-compass.localhost"), "http://market-compass.localhost")

    def test_owner_write_must_be_read_back(self):
        payload = prepare("proposeTHAT Market Compass improve our daily work",
                          "Market Compass", "Find a measurable improvement")
        record = {
            "id": "mcpt-" + "a" * 24, "request": payload,
            "mode": "owner-improvement", "research_completed": False,
            "owner": "marvelousempire/app-market-compass",
            "authority": {"trade_execution": False, "score_influence": False},
        }
        calls = []
        def fake_open(request, timeout):
            calls.append((request.get_method(), request.full_url))
            return _Response(json.dumps(record).encode())
        readback = deliver(payload, "http://127.0.0.1:8000", opener=fake_open)
        self.assertEqual(readback["id"], record["id"])
        self.assertEqual([method for method, _ in calls], ["POST", "GET"])
        self.assertTrue(calls[1][1].endswith(record["id"]))

    def test_rejects_false_execution_or_missing_readback(self):
        payload = prepare("proposeTHAT Market Compass improve our daily work",
                          "Market Compass", "Find a measurable improvement")
        first = {"id": "mcpt-" + "b" * 24}
        second = {"id": first["id"], "request": payload, "research_completed": False,
                  "authority": {"trade_execution": True, "score_influence": False}}
        replies = iter([first, second])
        def fake_open(request, timeout):
            return _Response(json.dumps(next(replies)).encode())
        with self.assertRaises(ValueError):
            deliver(payload, "http://127.0.0.1:8000", opener=fake_open)


if __name__ == "__main__":
    unittest.main()
