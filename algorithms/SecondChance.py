def second_chance_substituir(cache, texto_escolhido, ponteiro):
    chaves = list(cache.keys())  # Lista inicial das chaves

    while True:
        chave = chaves[ponteiro]  # Item atual apontado pelo ponteiro

        # Caso o bit R seja 0 → remover
        if cache[chave]["R"] == 0:
            print(f"Removendo texto {chave} e colocando {texto_escolhido}.")
            del cache[chave]  # Remove o item antigo
            cache[texto_escolhido] = {"R": 1}  # Novo item com R=1 (recém usado)

            # Recria lista de chaves, pois o cache mudou
            chaves = list(cache.keys())

            # Atualiza o ponteiro (posição seguinte, circular)
            ponteiro = (ponteiro + 1) % len(chaves)
            break

        else:
            # Bit R=1 → dá segunda chance e zera
            cache[chave]["R"] = 0
            ponteiro = (ponteiro + 1) % len(chaves)

    return ponteiro
