"""Regression test for the length/height switch at 24 months (issue #1).

WHO Child Growth Standards: the length-based standards (weight-for-length) cover
birth to 730 days, and the height-based standards (weight-for-height) start at
731 days (WHO MGRS, Methods and development, 2006, p. xviii and section 6.1;
WHO Anthro manual section 3.2.3). An age of exactly 24 months is 730.5 days,
which rounds to day 731, so it must use weight-for-height.
"""
import os
import sys
import unittest
from unittest import mock

# Import the module directly: the package's `import exceptions` is a Python 2
# style relative import, so import from inside the package directory.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), os.pardir, 'cgmzscore'))
import cgmzscore as cz  # noqa: E402


class TestLengthHeightSwitch(unittest.TestCase):
    def chart_used(self, method, age_in_months):
        calc = cz.Calculator()
        with mock.patch.object(cz.Calculator, 'z_score_measurement', return_value=0) as m:
            getattr(calc, method)(weight='8.9', age_in_months=age_in_months, sex='F', height='82.0')
        return m.call_args[0][0]

    def test_just_under_24_months_uses_weight_for_length(self):
        # 23.98 months = 730.0 days -> last day of the length-based standard
        self.assertEqual(self.chart_used('zScore_wfh', '23.98'), 'wfl')
        self.assertEqual(self.chart_used('zScore_wfl', '23.98'), 'wfl')

    def test_exactly_24_months_uses_weight_for_height(self):
        # 24 months = 730.5 days -> day 731 -> first day of the height-based standard
        self.assertEqual(self.chart_used('zScore_wfh', '24'), 'wfh')
        self.assertEqual(self.chart_used('zScore_wfl', '24'), 'wfh')

    def test_over_24_months_uses_weight_for_height(self):
        self.assertEqual(self.chart_used('zScore_wfh', '25'), 'wfh')


if __name__ == '__main__':
    unittest.main()
