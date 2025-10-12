import unittest
from unittest.mock import patch, mock_open
import os
import json
import matplotlib.pyplot as plt
from simulation.simulation_functions import *

class TestSimulationFunctions(unittest.TestCase):

    def test_sorteio_aleatorio(self):
        with patch('random.randint', return_value=50):
            self.assertEqual(sorteio_aleatorio(), 50)

    def test_sorteio_poisson(self):
        with patch('numpy.random.poisson', return_value=50):
            # 50 % 100 + 1 = 51
            self.assertEqual(sorteio_poisson(), 51)

    def test_sorteio_ponderado(self):
        with patch('random.choices', return_value=[35]):
            self.assertEqual(sorteio_ponderado(), 35)

    @patch('os.makedirs')
    @patch('matplotlib.pyplot.savefig')
    @patch('matplotlib.pyplot.close')
    @patch('matplotlib.pyplot.figure')
    @patch('matplotlib.pyplot.bar')
    @patch('matplotlib.pyplot.title')
    @patch('matplotlib.pyplot.ylabel')
    @patch('matplotlib.pyplot.grid')
    @patch('matplotlib.pyplot.text')
    @patch('matplotlib.pyplot.ylim')
    @patch('matplotlib.pyplot.tight_layout')
    @patch('matplotlib.pyplot.xticks')
    @patch('matplotlib.pyplot.legend')
    def test_gerar_graficos(self, *args):
        resultados = [
            {'tipo_sorteio': 'Teste', 'algoritmo': 'FIFO', 'tempo_medio_ms': 1, 'hits': 10, 'misses': 5},
            {'tipo_sorteio': 'Teste', 'algoritmo': 'LRU', 'tempo_medio_ms': 0.5, 'hits': 12, 'misses': 3}
        ]
        gerar_graficos(resultados)
        # Check if docs folder is created
        os.makedirs.assert_called_with("docs", exist_ok=True)
        # Check if savefig was called for each plot
        self.assertEqual(plt.savefig.call_count, 3)
        plt.savefig.assert_any_call('docs/Teste_tempo.png', dpi=150)
        plt.savefig.assert_any_call('docs/Teste_hits_misses.png', dpi=150)
        plt.savefig.assert_any_call('docs/Teste_hit_rate.png', dpi=150)

    @patch("builtins.open", new_callable=mock_open)
    @patch("json.dump")
    def test_alterar_algorithm(self, mock_json_dump, mock_file):
        with patch("json.load", return_value={"algorithm": "OLD"}):
            alterar_algorithm("NEW")

        mock_file.assert_any_call("core/settings.json", "r")
        mock_file.assert_any_call("core/settings.json", "w")

        # json.dump is called with (object, file_handle, indent=2)
        self.assertEqual(mock_json_dump.call_args[0][0], {"algorithm": "NEW"})
        self.assertEqual(mock_json_dump.call_args[1]['indent'], 2)


if __name__ == '__main__':
    unittest.main()
