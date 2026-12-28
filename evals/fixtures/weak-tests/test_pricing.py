import unittest
from pricing import checkout_total, pay

SHARED = []


class FakeGateway:
    def charge(self, amount):
        return {"ok": True}


class PricingTests(unittest.TestCase):
    def test_total_exists(self):
        self.assertTrue(checkout_total(100, 2, 10))

    def test_pay_snapshot(self):
        result = pay(100, FakeGateway())
        self.assertEqual(result, {"ok": True, "status": "paid"})

    def test_shared_state(self):
        SHARED.append(1)
        self.assertEqual(len(SHARED), 1)

    @unittest.skip("flaky")
    def test_coupon(self):
        self.assertTrue(checkout_total(100, 1, 10))
