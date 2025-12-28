import unittest

def calculate(operator, num1, num2):
     """Extract calculation logic for testing"""
     if operator == "+":
          return num1 + num2
     elif operator == "-":
          return num1 - num2
     elif operator == "*":
          return num1 * num2
     elif operator == "/":
          return num1 / num2
     return None

class TestBroCalculator(unittest.TestCase):
     
     def test_addition(self):
          result = calculate("+", 5, 3)
          self.assertEqual(result, 8)
     
     def test_subtraction(self):
          result = calculate("-", 10, 3)
          self.assertEqual(result, 7)
     
     def test_multiplication(self):
          result = calculate("*", 4, 5)
          self.assertEqual(result, 20)
     
     def test_division(self):
          result = calculate("/", 10, 2)
          self.assertEqual(result, 5)
     
     def test_invalid_operator(self):
          result = calculate("&", 5, 3)
          self.assertIsNone(result)

if __name__ == '__main__':
     unittest.main()