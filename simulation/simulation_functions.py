import time
import random
import numpy as np
import matplotlib.pyplot as plt
import os
import json


def sorteio_aleatorio():
    return random.randint(1, 100)

def sorteio_poisson():
    return int(np.random.poisson(50)) % 100 + 1

def sorteio_ponderado():
    pesos = [0.43 if 30 <= i <= 40 else 0.57 / 90 for i in range(1, 101)]
    return random.choices(range(1, 101), weights=pesos, k=1)[0]

def simular_algoritmo(nome_algoritmo, func_substituir, sorteio_func, simulation_runs, cache_size):
    cache = {}
    total_hits = 0
    total_misses = 0
    tempos = []

    for _ in range(simulation_runs):
        texto_escolhido = int(sorteio_func())  # garante que é inteiro
        inicio = time.perf_counter()

        # --- Se o texto já está no cache → HIT
        if texto_escolhido in cache:
            total_hits += 1
            cache[texto_escolhido]["last_used"] = time.time()  # atualiza timestamp

        # --- Se o texto não está no cache → MISS
        else:
            total_misses += 1

            # Se o cache estiver cheio, substitui usando o algoritmo correspondente
            if len(cache) >= cache_size:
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

def relatorio_terminal(resultados):
    print("\n" + "="*30)
    print(" RELATÓRIO FINAL DE SIMULAÇÃO")
    print("="*30 + "\n")

    melhor_geral = None
    maior_taxa_geral = 0
    menor_tempo_geral = float("inf")

    # Agrupar resultados por tipo de sorteio
    tipos = set(r["tipo_sorteio"] for r in resultados)
    usuario = 1
    for tipo in tipos:

        subset = [r for r in resultados if r["tipo_sorteio"] == tipo]
        print(f"Usuário {usuario} ({tipo})")

        melhor = None
        melhor_taxa = 0

        for r in subset:
            total = r["hits"] + r["misses"]
            taxa = (r["hits"] / total) * 100 if total > 0 else 0
            print(f"  • {r['algoritmo']:<5} → Hits: {r['hits']:<3} | Misses: {r['misses']:<3} "
                  f"| Hit Rate: {taxa:.1f}% | Tempo médio: {r['tempo_medio_ms']:.6f} ms")

            # Encontrar melhor por sorteio
            if taxa > melhor_taxa:
                melhor_taxa = taxa
                melhor = r

            # Atualiza o melhor geral
            if taxa > maior_taxa_geral or (taxa == maior_taxa_geral and r["tempo_medio_ms"] < menor_tempo_geral):
                maior_taxa_geral = taxa
                menor_tempo_geral = r["tempo_medio_ms"]
                melhor_geral = r

        usuario += 1

        print(f"  → Melhor algoritmo: **{melhor['algoritmo']}** (taxa {melhor_taxa:.1f}%)\n")

    print("="*30)
    print(f"ALGORITMO MAIS EFICIENTE (GERAL): {melhor_geral['algoritmo']}")
    print(f"   → Combina maior taxa de acerto média e bom tempo de resposta.")
    print("="*30 + "\n")

    return melhor_geral['algoritmo']

def escolher_algoritmo(algoritmo_mais_eficiente):
    while True:
        escolha = input(f"\nDeseja usar o algoritmo sugerido ({algoritmo_mais_eficiente})? [S/N]: ").strip().upper()

        if escolha == "S":
            alterar_algorithm(algoritmo_mais_eficiente)
            break

        elif escolha == "N":
            while True:
                print("\nEscolha o algoritmo:")
                print("1 - FIFO")
                print("2 - LRU")
                print("3 - MRU")

                num = input("Digite o número: ").strip()

                if num == "1":
                    alterar_algorithm("FIFO")
                    break
                elif num == "2":
                    alterar_algorithm("LRU")
                    break
                elif num == "3":
                    alterar_algorithm("MRU")
                    break
                else:
                    print("Opção inválida. Tente novamente.")
                    continue  # volta pro início do while interno
            break  # sai do while externo depois de escolher manualmente

        else:
            print("Opção inválida. Digite apenas S ou N.")

def alterar_algorithm(novo_valor):
    # 1. Abre e lê o conteúdo atual do JSON
    with open("core/settings.json", "r") as f:
        dados = json.load(f)

    # 2. Altera o valor da chave desejada
    dados['algorithm'] = novo_valor

    # 3. Sobrescreve o arquivo com o novo conteúdo
    with open("core/settings.json", "w") as f:
        json.dump(dados, f, indent=2)