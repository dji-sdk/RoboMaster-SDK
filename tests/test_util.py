# -*-coding:utf-8-*-
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from robomaster import util


class TestUnitChecker(unittest.TestCase):
    def test_zero_lower_bound_clamps(self):
        checker = util.UnitChecker('color rgb', default=0, start=0, end=255, step=1, decimal=0)
        self.assertEqual(checker.check(999), 255)
        self.assertEqual(checker.check(-5), 0)
        self.assertEqual(checker.check(128), 128)

    def test_color_checker_clamps(self):
        self.assertEqual(util.COLOR_VALUE_CHECKER.check(999), 255)
        self.assertEqual(util.COLOR_VALUE_CHECKER.check(-5), 0)

    def test_default_property(self):
        checker = util.UnitChecker('pwm freq', default=1000, start=0, end=100, step=1, decimal=0, scale=10)
        self.assertEqual(checker.default, 1000)
        self.assertEqual(util.COLOR_VALUE_CHECKER.default, 0)

    def test_none_bounds_do_not_clamp(self):
        checker = util.UnitChecker('gimbal atti pitch', default=0, start=None, end=None, step=1, decimal=2, scale=10)
        self.assertEqual(checker.check(12345), 12345)

    def test_nonzero_bounds_still_clamp(self):
        checker = util.UnitChecker('gimbal pitch target', default=0, start=-20.0, end=35.0, step=1, decimal=0, scale=10)
        self.assertEqual(checker.check(99), 35.0)
        self.assertEqual(checker.check(-99), -20.0)


if __name__ == '__main__':
    unittest.main()
