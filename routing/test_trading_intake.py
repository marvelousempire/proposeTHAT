import unittest
from trading_intake import route

class TradingRoutingTests(unittest.TestCase):
    def test_invo(self):
        self.assertEqual(route("Invo trading app")["route"], "market-compass")
    def test_bot(self):
        self.assertEqual(route("trading bot repository")["route"], "market-compass")
    def test_indicator(self):
        self.assertEqual(route("MACD technical indicator skill")["route"], "market-compass")
    def test_strategy(self):
        self.assertEqual(route("options trading strategy video")["route"], "market-compass")
    def test_not_trading(self):
        self.assertEqual(route("ComfyUI Photoshoot")["route"], "proposeTHAT")
    def test_ambiguous(self):
        self.assertEqual(route("training bots")["route"], "needs-clarification")
    def test_no_trade(self):
        self.assertIs(route("copy-trading platform")["trade_execution"], False)
    def test_owner_improvement_explicit(self):
        p = route("proposeTHAT Market Compass: audit the research handbook")
        self.assertEqual((p["route"], p["mode"]), ("market-compass", "owner-improvement"))
        self.assertEqual(p["rule"], "inspect-existing-product-before-proposing")
        self.assertIs(p["automatic_owner_intake"], False)
    def test_owner_improvement_natural_language(self):
        self.assertEqual(
            route("Improve Market Compass without duplicating nodes")["mode"],
            "owner-improvement",
        )
    def test_external_compare_is_not_owner_self_review(self):
        p = route("proposeTHAT compare Invo trading with Market Compass")
        self.assertEqual(p["mode"], "outside-trading-source")
        self.assertEqual(p["rule"], "mandatory-two-way-comparison")
    def test_market_standalone_is_trading_source(self):
        self.assertEqual(route("Market Compass")["mode"], "outside-trading-source")
    def test_research_only_in_both_modes(self):
        for description in (
            "proposeTHAT Market Compass improvements",
            "Review RSI trading bot",
        ):
            p = route(description)
            self.assertIs(p["trade_execution"], False)
            self.assertIs(p["score_influence"], False)
            self.assertIs(p["automatic_owner_intake"], False)
    def test_type_and_empty(self):
        with self.assertRaises(TypeError):
            route(None)
        self.assertEqual(route("  ")["route"], "needs-clarification")

if __name__ == "__main__":
    unittest.main()
