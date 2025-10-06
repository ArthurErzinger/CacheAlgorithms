import random
import time
import numpy as np
from core.functions import check_cache, check_tamanho, load_algoritmo

def simular_usuario(cache, tipo_sorteio):

    total_hits = 0
    total_misses = 0
    tempos = []

    algoritmo = load_algoritmo()  # lê de settings.json

    for i in range(200):
        # 1️⃣ Sorteio do texto
        if tipo_sorteio == "aleatorio":
            texto_id = random.randint(1, 100)

        elif tipo_sorteio == "poisson":
            texto_id = int(np.random.poisson(50))
            if texto_id < 1 or texto_id > 100:
                texto_id = random.randint(1, 100)

        elif tipo_sorteio == "ponderado":
            textos = list(range(1, 101))
            pesos = [0.43 if 30 <= t <= 40 else 0.57 / 90 for t in textos]
            texto_id = random.choices(textos, weights=pesos, k=1)[0]

        # 2️⃣ Medir tempo e verificar hit/miss
        hit_antes = texto_id in cache
        inicio = time.time()
        check_cache(cache, texto_id)  # usa seu sistema real
        fim = time.time()

        if hit_antes:
            total_hits += 1
        else:
            total_misses += 1

        tempos.append(fim - inicio)

    # 3️⃣ Retornar resultados
    print({
        "algoritmo": algoritmo,
        "hits": total_hits,
        "misses": total_misses,
        "tempo_medio_ms": (sum(tempos) / len(tempos)) * 1000
    })

