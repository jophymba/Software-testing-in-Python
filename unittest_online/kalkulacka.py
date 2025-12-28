class Kalkulacka:
    """
    Třída Kalkulacka poskytuje základní matematické operace.

    Umožňuje sčítání a dělení dvou čísel.
    """

    def secti(self, a, b):
        """
        Sečte dvě čísla.

        Parametry:
            a (int/float): První sčítanec.
            b (int/float): Druhý sčítanec.

        Vrací:
            int/float: Součet parametrů a a b.
        """
        return a + b
     
    def vydel(self, a, b):
        """
        Vydělí první číslo druhým.

        Parametry:
            a (int/float): Dělenec.
            b (int/float): Dělitel (nesmí být nula).

        Vyvolává:
            ValueError: Pokud je dělitel (b) roven nule.

        Vrací:
            float: Výsledek dělení a / b.
        """
        if b == 0:
            raise ValueError("Nelze vydelit nulou")
        return a / b

