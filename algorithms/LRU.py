def lru_substituir(cache, texto_escolhido):

    # Função auxiliar para obter o tempo de último uso (sem lambda)
    def obter_last_used(chave):
        return cache[chave]["last_used"]

    # Encontra a chave com o menor valor de 'last_used'
    chave_menos_usada = min(cache, key=obter_last_used)

    # Remove o item menos usado do cache
    del cache[chave_menos_usada]
