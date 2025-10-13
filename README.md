# Simulação de Algoritmos de Cache

Este projeto, desenvolvido como parte da Atividade Avaliativa RA2, simula e compara o desempenho de diferentes algoritmos de substituição de cache para um aplicativo de leitura de textos.

## Integrantes do Grupo

*   Anderson Cesar de Azevedo de Souza Filho
*   Arthur Erzinger de Lima
*   Mateus Marochi Andretta de CastroMateus Marochi Andretta de Castro
*   Matheus Mazzucco dos Santos

## Descrição do Projeto

A empresa "Texto é Vida" precisa de um aplicativo de terminal (Windows/Linux) que minimize o tempo de carregamento de 100 arquivos de texto armazenados em um disco lento. Para isso, foi implementado um sistema de cache em memória capaz de armazenar até 10 textos.

O projeto avalia três algoritmos de substituição de cache (FIFO, LRU, MRU) para determinar o mais eficiente para a demanda da empresa. A avaliação é feita através de um modo de simulação que mede o tempo de acesso, a taxa de acertos (`hit rate`) e as falhas (`misses`) sob diferentes padrões de acesso aos textos.

## Como Executar o Projeto

### Pré-requisitos

*   Python 3.8 ou superior
*   `pip` (gerenciador de pacotes do Python)

### Passos para Execução

1.  **Clone o repositório:**
    ```bash
    git clone <URL_DO_REPOSITORIO>
    cd CacheAlgorithms
    ```

2.  **Crie e ative um ambiente virtual (Recomendado):**

    *   **Em Linux/macOS:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

    *   **Em Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o programa:**
    ```bash
    python ra2_main.py
    ```

### Modos de Operação

*   **Modo de Leitura:** Ao iniciar, o programa pedirá o número de um texto (1 a 100). O sistema carregará o texto, usando o cache para acelerar o processo. Digite `0` para sair.
*   **Modo de Simulação:** Digite `-1` para iniciar o modo de simulação. O programa testará os algoritmos de cache com 3 usuários e 3 distribuições de acesso diferentes, gerando gráficos de desempenho na pasta `/docs`.

## Estrutura de Diretórios

*   `/core/`: Módulo principal com a interface para o usuário e a estrutura base do projeto.
*   `/algorithms/`: Módulos dos algoritmos de cache (FIFO, LRU, MRU).
*   `/simulation/`: Módulo responsável pelo modo de simulação e geração de dados.
*   `/texts/`: Os 100 arquivos de texto.
*   `/docs/`: Documentação e gráficos gerados pela simulação.
*   `ra2_main.py`: Arquivo principal do projeto.
*   `README.md`: Este arquivo.

## Relatório de Testes

Conforme solicitado, cada módulo foi testado para garantir seu correto funcionamento.

### Testes do Módulo `core` (Aluno A)

*   **Funcionalidade Testada:** Interação com o usuário, leitura de entrada (textos, 0 para sair, -1 para simulação) e chamada correta dos módulos de cache.
*   **Como foi testado:** Execução manual do `ra2_main.py` e inserção de valores válidos (1-100), inválidos (letras, números fora do range) e de controle (0, -1).
*   **Resultados:** O loop principal se comporta como esperado, tratando entradas inválidas e direcionando a aplicação para os modos corretos. A integração com a função de verificação de cache foi validada.

### Testes do Módulo `algorithms`

*   **FIFO (Aluno B):**
    *   **Funcionalidade Testada:** Lógica de inserção e remoção "First-In, First-Out".
    *   **Como foi testado:** Foi criado um script de teste (`/tests/test_algorithms.py`) que instancia o cache FIFO, adiciona elementos até sua capacidade máxima e verifica se, ao adicionar um novo elemento, o mais antigo é removido.
    *   **Resultados:** O algoritmo removeu corretamente o primeiro item inserido quando o cache atingiu sua capacidade máxima e um novo item foi adicionado.

*   **LRU (Aluno C):**
    *   **Funcionalidade Testada:** Lógica de remoção do item "Menos Recentemente Usado".
    *   **Como foi testado:** (Descrever aqui os testes, similar ao FIFO. Ex: script que enche o cache, acessa um item antigo para torná-lo "recentemente usado" e verifica se outro item é removido na próxima inserção).
    *   **Resultados:** (Descrever os resultados).

*   **MRU (Aluno D):**
    *   **Funcionalidade Testada:** Lógica de remoção do item "Mais Recentemente Usado".
    *   **Como foi testado:** (Descrever aqui os testes, similar ao FIFO).
    *   **Resultados:** (Descrever os resultados).

### Testes do Módulo `simulation` (Aluno D)

*   **Funcionalidade Testada:** Geração de padrões de acesso (aleatório, Poisson, ponderado), coleta de métricas (hit, miss, tempo) e criação dos gráficos.
*   **Como foi testado:** O modo de simulação foi executado e os gráficos gerados na pasta `/docs` foram analisados para verificar se os dados eram consistentes e se os três padrões de distribuição foram aplicados.
*   **Resultados:** A simulação foi concluída com sucesso, gerando 9 gráficos que correspondem às combinações de algoritmos e distribuições, com dados coerentes para análise de desempenho.
