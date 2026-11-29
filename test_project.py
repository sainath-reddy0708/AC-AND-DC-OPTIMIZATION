import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from project import ElectricalLoad
from algorithm import calculate_source_power, optimize_load


class TestACDCOptimization(unittest.TestCase):

    def setUp(self):
        self.load = ElectricalLoad(
            name="Test Load",
            power_w=100,
            ac_voltage=230,
            dc_voltage=48,
            ac_resistance=0.5,
            dc_resistance=0.1,
            ac_efficiency=0.95,
            dc_efficiency=0.98,
            power_factor=0.9
        )

    def test_source_power(self):
        source, loss = calculate_source_power(
            100, 230, 0.5, 0.95, 0.9
        )

        self.assertGreater(source, 100)
        self.assertGreaterEqual(loss, 0)

    def test_optimization(self):
        result = optimize_load(self.load)

        self.assertIn(
            result.selected_system,
            ["AC", "DC", "Equal"]
        )

        self.assertGreater(result.ac_source_power, 0)
        self.assertGreater(result.dc_source_power, 0)

    def test_savings(self):
        result = optimize_load(self.load)

        self.assertGreaterEqual(result.savings, 0)

    def test_negative_power(self):
        self.load.power_w = -100

        from utilities import validate_load

        with self.assertRaises(ValueError):
            validate_load(self.load)


if __name__ == "__main__":
    unittest.main()
