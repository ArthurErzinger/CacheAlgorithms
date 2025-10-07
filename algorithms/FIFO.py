def fifo_substituir(cache, texto_escolhido):
    chave_mais_antiga = list(cache.keys())[0]
    del cache[chave_mais_antiga]