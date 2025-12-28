import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
     def setUp(self):
          self.calc = Calculator()

     def test_secti(self):
          self.assertEqual(self.calc.secti(2, 3), 5)
          self.assertEqual(self.calc.secti(-1, 1), 0)
          self.assertEqual(self.calc.secti(0, 0), 0)

     def test_odecti(self):
          self.assertEqual(self.calc.odecti(5, 3), 2)
          self.assertEqual(self.calc.odecti(0, 5), -5)
          self.assertEqual(self.calc.odecti(1, 1), 0)

     def test_vynasob(self):
          self.assertEqual(self.calc.vynasob(3, 4), 12)
          self.assertEqual(self.calc.vynasob(-2, 3), -6)
          self.assertEqual(self.calc.vynasob(0, 5), 0)

     def test_vydel(self):
          self.assertEqual(self.calc.vydel(10, 2), 5)
          self.assertEqual(self.calc.vydel(7, 2), 3.5)
          self.assertEqual(self.calc.vydel(-6, 2), -3)

     def test_vydel_by_zero(self):
          with self.assertRaises(ValueError):
               self.calc.vydel(5, 0)

               def test_secti_with_floats(self):
                    self.assertEqual(self.calc.secti(1.5, 2.5), 4.0)
                    self.assertEqual(self.calc.secti(-1.5, 1.5), 0.0)

               def test_odecti_with_floats(self):
                    self.assertEqual(self.calc.odecti(5.5, 2.5), 3.0)
                    self.assertEqual(self.calc.odecti(1.5, 1.5), 0.0)

               def test_vynasob_with_floats(self):
                    self.assertEqual(self.calc.vynasob(2.5, 4), 10.0)
                    self.assertEqual(self.calc.vynasob(-2.5, 2), -5.0)

               def test_vydel_with_floats(self):
                    self.assertEqual(self.calc.vydel(5.0, 2), 2.5)
                    self.assertEqual(self.calc.vydel(10.5, 3), 3.5)


if __name__ == '__main__':
     unittest.main()