import unittest
from calculs.core import additionner, soustraire, multiplier, division

# ... à la fin de ta classe de test :
def test_division(self):
    self.assertEqual(division(10, 2), 5)
    with self.assertRaises(ZeroDivisionError):
       division(10, 0)

class TestOperations(unittest.TestCase):
    
    def test_ajouter(self):
        self.assertEqual(additionner(2, 3), 5)
        self.assertEqual(additionner(-1, 1), 0)

    def test_soustraire(self):
        # Ce calcul donne un résultat positif, il doit passer
        self.assertEqual(soustraire(10, 4), 6)
        
        # Ce calcul donnerait un résultat négatif, on vérifie que l'erreur est bien levée
        with self.assertRaises(ArithmeticError):
            soustraire(1, 4)

    def test_multiplier(self):
        self.assertEqual(multiplier(3, 4), 12)

if __name__ == '__main__':
    unittest.main()
