from algorithms.FIFO import fifo_substituir
from algorithms.LRU import lru_substituir
from algorithms.MRU import mru_substituir
from simulation.simulation_functions import *


from core.functions import load_settings

def modo_simulacao():
    # Carrega configurações
    settings = load_settings()
    simulation_runs = settings.get("simulation_runs", 200)  # Padrão 200 se não encontrado
    cache_size = settings.get("cache_size", 10)  # Padrão 10 se não encontrado

    algoritmos = {
        "FIFO": fifo_substituir,
        "LRU": lru_substituir,
        "MRU": mru_substituir
    }

    sorteios = {
        "Aleatório": sorteio_aleatorio,
        "Poisson": sorteio_poisson,
        "Ponderado": sorteio_ponderado
    }

    resultados = []
    usuario = 1

    for nome_sorteio, sorteio_func in sorteios.items():
        print(f"\nUsuário {usuario}:")
        for nome_algoritmo, func in algoritmos.items():
            print(f"Simulando {nome_algoritmo} com {nome_sorteio}...")
            resultado = simular_algoritmo(nome_algoritmo, func, sorteio_func, simulation_runs, cache_size)
            resultado["tipo_sorteio"] = nome_sorteio
            resultados.append(resultado)
        usuario += 1

    gerar_graficos(resultados)
    melhor_algoritmo = (relatorio_terminal(resultados))
    escolher_algoritmo(melhor_algoritmo)
