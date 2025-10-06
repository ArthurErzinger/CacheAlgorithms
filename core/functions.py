import time
import os
import json
from algorithms.LRU import lru_substituir
#from algorithms.FIFO import
from algorithms.Second_Chance import second_chance_substituir


def check_cache(cache, texto_escolhido):
    algoritmo_escolhido = load_algoritmo()

    # Percorre todos os itens do cache
    for chave, valor in cache.items():
        # Se o texto escolhido estiver no cache, ele simplesmente será printado no terminal e encerrará a função
        if chave == texto_escolhido:
            print_cache(cache, texto_escolhido)
            return None

    # Se terminar o loop sem encontrar, ele irá atrás do texto usando o indice e irá inclui-lo no cache
    if check_tamanho(cache) == True:
        retirar_texto(cache, texto_escolhido, algoritmo_escolhido)
        inserir_texto(cache, texto_escolhido)
    else:
        inserir_texto(cache, texto_escolhido)

    print(cache[texto_escolhido]["conteudo"])

    return None

def retirar_texto(cache, texto_escolhido, algoritmo_escolhido):
    if algoritmo_escolhido == "LRU":
        lru_substituir(cache, texto_escolhido)
    elif algoritmo_escolhido == "FIFO":
        #second_chance_substituir()
    elif algoritmo_escolhido == "Second_Chance":
        pass
    else:
        pass

def carregar_texto(texto_escolhido):
    # Monta o caminho completo até o arquivo
    caminho = os.path.join("texts", f"{texto_escolhido}.txt")

    with open(caminho, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()

    return conteudo

def inserir_texto(cache, texto_escolhido):
    texto = carregar_texto(texto_escolhido)
    cache[texto_escolhido] = {"conteudo": texto, "freq": 1, "last_used": time.time()}
    return None

def print_cache(cache, texto_escolhido):
    texto = cache[texto_escolhido]["conteudo"]
    print(texto)

    return None

def check_tamanho(cache):
    if len(cache) >= 10:
        return True
    else:
        return False

def load_algoritmo():
    with open("core/settings.json", "r", encoding="utf-8") as arquivo:
        configuracoes = json.load(arquivo)
        return configuracoes["algorithm"]