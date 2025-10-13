# ra2_main.py

from core.functions import *
from simulation.simulator import *
import time

cache = {}


settings = load_settings()
tamanho_maximo = settings["cache_size"]

while True:
    try:
        print("\n=== SISTEMA DE LEITURA - TEXTO É VIDA ===")
        print("Digite o número do texto que deseja abrir. (1-100)")
        print("Digite 0 para sair.")
        print("Digite -1 para entrar no modo de simulação.\n")
        escolha = int(input("Número do texto: "))

        if escolha == 0:
            print("Encerrando o programa...")
            break

        elif escolha == -1:
            print("\nEntrando no modo de simulação...\n")
            modo_simulacao()

        elif 1 <= escolha <= 100:
            check_cache(cache, escolha, tamanho_maximo)

        else:
            print("Escolha inválida. Digite um número entre 1 e 100, -1 ou 0.")

    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
