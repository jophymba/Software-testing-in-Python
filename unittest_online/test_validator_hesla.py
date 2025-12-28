from unittest import TestCase
from validator_hesla import ValidatorHesla

class TestValidatorHesla(TestCase):

    def setUp(self):
        self.validator = ValidatorHesla()


    def test_prazdne_heslo(self):
        self.assertFalse(self.validator.validuj("")), "prázdné heslo by mělo být false"

    def test_kratke_heslo(self):
        self.assertFalse(self.validator.validuj("abc2"))

    def test_dlouhe_heslo_bez_cislic(self):
        self.assertFalse(self.validator.validuj("abcdefg"))

    def test_dlouhe_heslo_s_cislicemi(self):
        self.assertTrue(self.validator.validuj("abcdefg123"))