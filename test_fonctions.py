import unittest
from fonctions import ajouter_tache

class TestTaches(unittest.TestCase):
    def test_ajout(self):
        t = []
        self.assertTrue(ajouter_tache(t, 'test'))
        self.assertEqual(len(t), 1)

if __name__ == '__main__':
    unittest.main()
