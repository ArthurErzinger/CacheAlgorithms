import time
import random
import numpy as np
import matplotlib.pyplot as plt
import os
from algorithms.FIFO import fifo_substituir
from algorithms.LRU import lru_substituir
from algorithms.SecondChance import second_chance_substituir

def simular_algoritmo(nome_algoritmo, func_substituir, sorteio_func):
    cache = {}
    total_hits = 0
    total_misses = 0
    tempos = []
    ponteiro = 0  # usado pelo SecondChance

    for _ in range(200):
        texto_escolhido = int(sorteio_func())  # garante que é inteiro
        inicio = time.perf_counter()

        # --- Se o texto já está no cache → HIT
        if texto_escolhido in cache:
            total_hits += 1
            cache[texto_escolhido]["R"] = 1  # marca como usado
            cache[texto_escolhido]["last_used"] = time.time()  # atualiza timestamp

        # --- Se o texto não está no cache → MISS
        else:
            total_misses += 1

            # Se o cache estiver cheio, substitui usando o algoritmo correspondente
            if len(cache) >= 10:
                if func_substituir.__name__ == "second_chance_substituir":
                    ponteiro = func_substituir(cache, texto_escolhido, ponteiro)
                else:
                    func_substituir(cache, texto_escolhido)
            else:
                # adiciona o texto novo com os campos que os algoritmos precisam
                cache[texto_escolhido] = {"R": 1, "last_used": time.time()}

        fim = time.perf_counter()
        tempos.append(fim - inicio)

    return {
        "algoritmo": nome_algoritmo,
        "hits": total_hits,
        "misses": total_misses,
        "tempo_medio_ms": (sum(tempos) / len(tempos)) * 1000
    }


def modo_simulacao():
    # 3 funções de sorteio diferentes
    def sorteio_aleatorio():
        return random.randint(1, 100)

    def sorteio_poisson():
        return int(np.random.poisson(50)) % 100 + 1

    def sorteio_ponderado():
        pesos = [0.43 if 30 <= i <= 40 else 0.57 / 90 for i in range(1, 101)]
        return random.choices(range(1, 101), weights=pesos, k=1)[0]

    algoritmos = {
        "FIFO": fifo_substituir,
        "LRU": lru_substituir,
        "SecondChance": second_chance_substituir
    }

    sorteios = {
        "Aleatório": sorteio_aleatorio,
        "Poisson": sorteio_poisson,
        "Ponderado": sorteio_ponderado
    }

    resultados = []
    for nome_algoritmo, func in algoritmos.items():
        for nome_sorteio, sorteio_func in sorteios.items():
            print(f"Simulando {nome_algoritmo} com {nome_sorteio}...")
            resultado = simular_algoritmo(nome_algoritmo, func, sorteio_func)
            resultado["tipo_sorteio"] = nome_sorteio
            resultados.append(resultado)

    gerar_graficos(resultados)

def gerar_graficos(resultados):
    os.makedirs("docs", exist_ok=True)  # cria pasta se não existir

    for tipo_sorteio in set(r["tipo_sorteio"] for r in resultados):
        subset = [r for r in resultados if r["tipo_sorteio"] == tipo_sorteio]

        nomes = [r["algoritmo"] for r in subset]
        tempos = [r["tempo_medio_ms"] for r in subset]
        hits = [r["hits"] for r in subset]
        misses = [r["misses"] for r in subset]

        # === Gráfico 1: Tempo médio (em milissegundos)
        plt.figure(figsize=(8, 5))
        bars = plt.bar(nomes, tempos, color=["#4a90e2", "#50e3c2", "#f5a623"])
        plt.title(f"Tempo médio por algoritmo - {tipo_sorteio}")
        plt.ylabel("Tempo médio (ms)")
        plt.grid(axis="y", linestyle="--", alpha=0.5)

        # Exibe o valor acima das barras, formatado
        for bar, tempo in zip(bars, tempos):
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{tempo:.2f}",
                ha="center",
                va="bottom",
                fontsize=9,
            )

        plt.ylim(0, max(tempos) * 1.2)  # ajusta o limite superior do eixo Y
        plt.tight_layout()
        plt.savefig(f"docs/{tipo_sorteio}_tempo.png", dpi=150)
        plt.close()

        # === Gráfico 2: Hits e Misses lado a lado (melhor comparação)
        plt.figure(figsize=(8, 5))
        x = range(len(nomes))
        plt.bar(x, hits, width=0.4, label="Hits", color="#7ed321")
        plt.bar([i + 0.4 for i in x], misses, width=0.4, label="Misses", color="#d0021b")
        plt.xticks([i + 0.2 for i in x], nomes)
        plt.title(f"Cache Hits vs Misses - {tipo_sorteio}")
        plt.ylabel("Quantidade")
        plt.grid(axis="y", linestyle="--", alpha=0.5)
        plt.legend()
        plt.tight_layout()
        plt.savefig(f"docs/{tipo_sorteio}_hits_misses.png", dpi=150)
        plt.close()

        # === Gráfico 3 (extra): Taxa de acerto (%)
        taxas_acerto = [
            (r["hits"] / (r["hits"] + r["misses"])) * 100 if (r["hits"] + r["misses"]) > 0 else 0
            for r in subset
        ]
        plt.figure(figsize=(8, 5))
        bars = plt.bar(nomes, taxas_acerto, color="#9013fe")
        plt.title(f"Taxa de Acerto (%) - {tipo_sorteio}")
        plt.ylabel("Cache Hit Rate (%)")
        plt.grid(axis="y", linestyle="--", alpha=0.5)
        for bar, taxa in zip(bars, taxas_acerto):
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                f"{taxa:.1f}%",
                ha="center",
                va="bottom",
                fontsize=9,
            )

        plt.ylim(0, 100)
        plt.tight_layout()
        plt.savefig(f"docs/{tipo_sorteio}_hit_rate.png", dpi=150)
        plt.close()

    print("✅ Simulação concluída! Gráficos salvos na pasta /docs")

