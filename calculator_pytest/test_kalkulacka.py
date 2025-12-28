import pytest
from kalkulacka import Kalkulacka

class TestKalkulacka:
     def setup_method(self):
          self.kalkulacka = Kalkulacka()

     def test_secti(self):
          assert self.kalkulacka.secti(2, 3) == 5
          assert self.kalkulacka.secti(-1, 1) == 0
          assert self.kalkulacka.secti(0, 0) == 0

     def test_odecti(self):
          assert self.kalkulacka.odecti(5, 3) == 2
          assert self.kalkulacka.odecti(0, 5) == -5
          assert self.kalkulacka.odecti(1, 1) == 0

     def test_vynasob(self):
          assert self.kalkulacka.vynasob(2, 3) == 6
          assert self.kalkulacka.vynasob(-2, 3) == -6
          assert self.kalkulacka.vynasob(0, 5) == 0

     def test_vydel(self):
          assert self.kalkulacka.vydel(6, 2) == 3
          assert self.kalkulacka.vydel(5, 2) == 2.5
          assert self.kalkulacka.vydel(-6, 2) == -3

     def test_vydel_zero(self):
          with pytest.raises(ValueError, match="Nelze dělit nulou!"):
               self.kalkulacka.vydel(5, 0)