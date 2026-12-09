import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ScenarioTests(unittest.TestCase):
    def test_scenario_values_and_order(self):
        with (ROOT / 'data/scenarios.csv').open(newline='', encoding='utf-8') as f:
            data = list(csv.DictReader(f))
        observed = {r['scenario']: float(r['wacc_percent']) for r in data}
        self.assertEqual(set(observed), {'Low', 'Base', 'High'})
        self.assertLess(observed['Low'], observed['Base'])
        self.assertLess(observed['Base'], observed['High'])
        self.assertAlmostEqual(observed['Base'], 7.65)
        for value in observed.values():
            self.assertTrue(0 < value < 100)

if __name__ == '__main__':
    unittest.main()
