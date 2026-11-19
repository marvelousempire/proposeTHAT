import unittest
from trading_intake import route

class TradingRoutingTests(unittest.TestCase):
    def test_invo(self):
        self.assertEqual(route("Invo trading app")["route"],"market-compass")
    def test_bot(self):
        self.assertEqual(route("trading bot repository")["route"],"market-compass")
    def test_indicator(self):
        self.assertEqual(route("MACD technical indicator skill")["route"],"market-compass")
    def test_strategy(self):
        self.assertEqual(route("options trading strategy video")["route"],"market-compass")
    def test_not_trading(self):
        self.assertEqual(route("ComfyUI Photoshoot")["route"],"proposeTHAT")
    def test_ambiguous(self):
        self.assertEqual(route("training bots")["route"],"needs-clarification")
    def test_no_trade(self):
        self.assertEqual(route("copy-trading platform")["trade_execution"],False)
if __name__=="__main__": unittest.main()
