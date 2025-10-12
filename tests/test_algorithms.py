import unittest
import time
from algorithms.FIFO import fifo_substituir
from algorithms.LRU import lru_substituir
from algorithms.MRU import mru_substituir

class TestAlgorithms(unittest.TestCase):

    def test_fifo_substituir(self):
        cache = {
            1: {"conteudo": "texto1", "last_used": time.time()},
            2: {"conteudo": "texto2", "last_used": time.time() + 1},
            3: {"conteudo": "texto3", "last_used": time.time() + 2},
        }
        fifo_substituir(cache, 4)
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertEqual(len(cache), 2)

    def test_lru_substituir(self):
        cache = {
            1: {"conteudo": "texto1", "last_used": 100},
            2: {"conteudo": "texto2", "last_used": 300},
            3: {"conteudo": "texto3", "last_used": 200},
        }
        lru_substituir(cache, 4)
        self.assertNotIn(1, cache)
        self.assertIn(2, cache)
        self.assertIn(3, cache)
        self.assertEqual(len(cache), 2)

    def test_mru_substituir(self):
        cache = {
            1: {"conteudo": "texto1", "last_used": 100},
            2: {"conteudo": "texto2", "last_used": 300},
            3: {"conteudo": "texto3", "last_used": 200},
        }
        mru_substituir(cache, 4)
        self.assertNotIn(2, cache)
        self.assertIn(1, cache)
        self.assertIn(3, cache)
        self.assertEqual(len(cache), 2)

if __name__ == '__main__':
    unittest.main()
