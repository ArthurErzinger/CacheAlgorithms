import unittest
from unittest.mock import patch, mock_open
import time
import os
from core.functions import *

class TestCoreFunctions(unittest.TestCase):

    def test_check_tamanho(self):
        self.assertFalse(check_tamanho({}, 5))
        self.assertTrue(check_tamanho({1: {}, 2: {}, 3: {}, 4: {}, 5: {}}, 5))

    @patch("builtins.open", new_callable=mock_open, read_data='{"algorithm": "TEST_ALGO"}')
    def test_load_settings(self, mock_file):
        settings = load_settings()
        self.assertEqual(settings, {"algorithm": "TEST_ALGO"})
        mock_file.assert_called_with("core/settings.json", "r", encoding="utf-8")

    @patch("core.functions.carregar_texto", return_value="conteudo do texto")
    def test_inserir_texto(self, mock_carregar_texto):
        cache = {}
        texto_escolhido = 1
        with patch('time.time', return_value=12345):
            inserir_texto(cache, texto_escolhido)
            self.assertIn(texto_escolhido, cache)
            self.assertEqual(cache[texto_escolhido]["conteudo"], "conteudo do texto")
            self.assertEqual(cache[texto_escolhido]["freq"], 1)
            self.assertEqual(cache[texto_escolhido]["last_used"], 12345)

    @patch("builtins.open", new_callable=mock_open, read_data="conteudo do arquivo de teste")
    def test_carregar_texto(self, mock_file):
        texto_escolhido = 999
        conteudo = carregar_texto(texto_escolhido)
        expected_path = os.path.join("texts", f"{texto_escolhido}.txt")
        mock_file.assert_called_with(expected_path, "r", encoding="utf-8")
        self.assertEqual(conteudo, "conteudo do arquivo de teste")

    @patch('core.functions.lru_substituir')
    def test_retirar_texto_lru(self, mock_lru):
        cache = {}
        retirar_texto(cache, 1, "LRU")
        mock_lru.assert_called_once_with(cache, 1)

    @patch('core.functions.mru_substituir')
    def test_retirar_texto_mru(self, mock_mru):
        cache = {}
        retirar_texto(cache, 1, "MRU")
        mock_mru.assert_called_once_with(cache, 1)

    @patch('core.functions.fifo_substituir')
    def test_retirar_texto_fifo(self, mock_fifo):
        cache = {}
        retirar_texto(cache, 1, "FIFO")
        mock_fifo.assert_called_once_with(cache, 1)

if __name__ == '__main__':
    unittest.main()
