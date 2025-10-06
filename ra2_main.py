from core.functions import *
#from simulation.simulator import *
import time


cache = {
    20: {"conteudo": "texto 1", "freq": 2, "last_used": time.time() - 10000},
    2: {"conteudo": "texto 2", "freq": 1, "last_used": time.time() - 75},
    3: {"conteudo": "texto 3", "freq": 5, "last_used": time.time() - 60},
    4: {"conteudo": "texto 4", "freq": 3, "last_used": time.time() - 45},
    5: {"conteudo": "texto 5", "freq": 1, "last_used": time.time() - 30},
    6: {"conteudo": "texto 6", "freq": 2, "last_used": time.time() - 15},
    7: {"conteudo": "texto 7", "freq": 4, "last_used": time.time() - 10},
    8: {"conteudo": "texto 8", "freq": 3, "last_used": time.time() - 5},
    9: {"conteudo": "texto 9", "freq": 1, "last_used": time.time() - 120},
    10: {"conteudo": "texto 10", "freq": 6, "last_used": time.time() - 2}
}


tamanho_máximo = 10

texto_escolhido = int(input("Qual texto você deseja? "))

check_cache(cache, texto_escolhido)
print(cache)

#simular_usuario(cache, "aleatorio")