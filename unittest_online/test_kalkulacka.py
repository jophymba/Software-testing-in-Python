from unittest import TestCase
from kalkulacka import Kalkulacka


class TestKalkulacka(TestCase):

    def setUp(self):
        self.kalkulacka = Kalkulacka()

    def test_secti(self):
        self.assertEqual(self.kalkulacka.secti(2, 2), 4, "2 a 2 by mělo být 4")
        self.assertEqual(self.kalkulacka.secti(2, -2), 0, "2 mínus 2 by mělo být 0")
        self.assertEqual(self.kalkulacka.secti(2, -2), 0, "2 mínus 2 by mělo být 0")

    def test_deleni(self):
        self.assertEqual(self.kalkulacka.vydel(2, 2), 1)
        with self.assertRaises(ValueError):
            self.kalkulacka.vydel(2, 0)