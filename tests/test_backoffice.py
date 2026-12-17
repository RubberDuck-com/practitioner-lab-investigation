import unittest

from settle.web.app import handle


class BackOfficePermissions(unittest.TestCase):
    def test_export_requires_settlement_read(self):
        self.assertEqual(handle("GET", "/exports/settlement", ["support_agent"]).status, 403)
        self.assertEqual(handle("GET", "/exports/settlement", ["accounting_ops"]).status, 200)

    def test_support_sees_the_order_lifecycle(self):
        response = handle("GET", "/support/orders/OR-411", ["support_agent"])
        self.assertEqual(response.status, 200)
        self.assertTrue(response.body["timeline"]["lifecycle"])

    def test_unknown_route(self):
        self.assertEqual(handle("GET", "/nowhere", ["accounting_ops"]).status, 404)


if __name__ == "__main__":
    unittest.main()
