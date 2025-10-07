# ra2_main.py

from core.functions import *
from simulation.simulator import *
import time

cache = {}

tamanho_maximo = 10

while True:
    try:
        print("\n=== SISTEMA DE LEITURA - TEXTO É VIDA ===")
        print("Digite o número do texto que deseja abrir. (1-100)")
        print("Digite 0 para sair.")
        print("Digite -1 para entrar no modo de simulação.\n")
        escolha = int(input("Número do texto: "))

        if escolha == 0:
            print("Encerrando o programa...")
            print(cache)
            break

        elif escolha == -1:
            print("\nEntrando no modo de simulação...\n")
            modo_simulacao()
            print("\nSimulação concluída.\n")

        elif 1 <= escolha <= 100:
            inicio = time.perf_counter()
            check_cache(cache, escolha, tamanho_maximo)
            fim = time.perf_counter()
            tempo_ms = (fim - inicio) * 1000
            print(f"Levou {tempo_ms} ms")

        else:
            print("Escolha inválida. Digite um número entre 1 e 100, -1 ou 0.")

    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")
