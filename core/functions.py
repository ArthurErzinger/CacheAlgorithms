import time, os, json, random
from algorithms.LRU import lru_substituir
from algorithms.FIFO import fifo_substituir
from algorithms.MRU import mru_substituir


def load_settings():
    with open("core/settings.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def check_cache(cache, texto_escolhido, tamanho_maximo):
    settings = load_settings()
    algoritmo_escolhido = settings["algorithm"]

    # Percorre todos os itens do cache
    for chave, valor in cache.items():
        # Se o texto escolhido estiver no cache, ele simplesmente será printado no terminal e encerrará a função
        if chave == texto_escolhido:
            cache[chave]["last_used"] = time.time()
            print(cache[chave]["conteudo"])
            return None

    # Se terminar o loop sem encontrar, ele irá atrás do texto usando o indice e irá inclui-lo no cache
    time.sleep(1) #Simular uma leitura em um disco com leitura lenta
    if check_tamanho(cache, tamanho_maximo):
        retirar_texto(cache, texto_escolhido, algoritmo_escolhido)

    inserir_texto(cache, texto_escolhido)

    print(cache[texto_escolhido]["conteudo"])

    return None

def retirar_texto(cache, texto_escolhido, algoritmo_escolhido):
    if algoritmo_escolhido == "FIFO":
        fifo_substituir(cache, texto_escolhido)
    elif algoritmo_escolhido == "MRU":
        mru_substituir(cache, texto_escolhido)
    elif algoritmo_escolhido == "LRU":
        lru_substituir(cache, texto_escolhido)
    else:
        print("Algoritmo inválido.\nCheque o arquivo core/settings.json")

def carregar_texto(texto_escolhido):
    caminho = os.path.join("texts", f"{texto_escolhido}.txt")

    with open(caminho, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.read()

    return conteudo

def inserir_texto(cache, texto_escolhido):
    texto = carregar_texto(texto_escolhido)
    cache[texto_escolhido] = {"conteudo": texto, "last_used": time.time()}
    return None

def check_tamanho(cache, tamanho_maximo):
    return len(cache) >= tamanho_maximo
