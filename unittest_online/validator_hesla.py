class ValidatorHesla:
     def validuj(self, heslo: str) -> bool:
          if len(heslo) <= 5:
           return False
          
          for znak in heslo:
              if znak.isdigit():
                  return True
          return False    
     
     def setUp(self):
        self.validator = ValidatorHesla()
    
    
     def test_prazdne_heslo(self):
        pass
    
     def test_kratke_heslo(self):
        pass
    
     def test_dlouhe_heslo_bez_cislic(self):
        pass
    
     def test_dlouhe_heslo_s_cislicemi(self):
        pass
