# 🧠 Algoritmos de Cache — RA2

Aplicativo de leitura de textos com **cache em memória** (capacidade configurável) e **modo de simulação** para comparar algoritmos de substituição.

> **Linguagem:** Python
> **Arquivo principal:** `ra2_main.py`
> **Textos:** 100 arquivos em `texts/` (`1.txt` … `100.txt`)
> **Gráficos da simulação:** gerados em `docs/`

---

## ⚡ Como executar (passo a passo)

> Esta é a parte mais importante: **rodar o seu código rapidamente**.

### 1) Entrar na pasta do projeto

```bash
# se você acabou de extrair o .zip
cd CacheAlgorithms
```

### 2) Criar e ativar um ambiente virtual

```bash
# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3) Instalar dependências

> Evita o erro “externally-managed-environment”. **Sempre** ative o venv antes de instalar.

```bash
pip install -r requirements.txt
# caso matplotlib não esteja no requirements
pip install matplotlib
```

### 4) Rodar o programa

```bash
python ra2_main.py
```

Você verá o menu:

```
=== SISTEMA DE LEITURA - TEXTO É VIDA ===
Digite o número do texto que deseja abrir. (1-100)
Digite 0 para sair.
Digite -1 para entrar no modo de simulação.
Número do texto: _
```

* **Leitura normal:** digite um número de `1` a `100` → o texto é exibido e o tempo (ms) é mostrado.
* **Sair:** digite `0`.
* **Simulação:** digite `-1` (detalhes abaixo).

---

## 🏗️ Estrutura do repositório

```
CacheAlgorithms/
├─ algorithms/                 # Algoritmos de reposição do cache
│  ├─ FIFO.py                  # fifo_substituir(...)
│  ├─ LRU.py                   # lru_substituir(...)
│  └─ MRU.py                   # mru_substituir(...)  ← algoritmo “extra”
│
├─ core/
│  ├─ functions.py             # check_cache, leitura de arquivos, temporização, inserção/remoção
│  └─ settings.json            # {"algorithm": "MRU" | "LRU" | "FIFO"}
│
├─ simulation/
│  └─ simulator.py             # modo de simulação e geração de gráficos
│
├─ texts/                      # 100 textos (1.txt ... 100.txt)
│
├─ docs/                       # gráficos gerados pela simulação
│  ├─ Aleatório_hits_misses.png
│  ├─ Aleatório_hit_rate.png
│  ├─ Aleatório_tempo.png
│  ├─ Poisson_hits_misses.png
│  ├─ Poisson_hit_rate.png
│  ├─ Poisson_tempo.png
│  ├─ Ponderado_hits_misses.png
│  ├─ Ponderado_hit_rate.png
│  └─ Ponderado_tempo.png
│
├─ ra2_main.py                 # loop principal (menu)
└─ requirements.txt            # numpy (e demais libs); instale também matplotlib
```

> Observação: se houver uma pasta `venv/` no ZIP, **não use**. Crie e ative **seu próprio** `.venv` como mostrado acima.

---

## ⚙️ Execução no modo **normal** (leitura)

1. **Capacidade do cache**
   No código principal há uma variável de capacidade (ex.: `tamanho_maximo`).
   Para cumprir o enunciado (**até 10 textos em cache**), **defina `10`**:

   ```python
   tamanho_maximo = 10
   ```

2. **Escolha do algoritmo durante o uso normal**
   Arquivo: `core/settings.json`

   ```json
   { "algorithm": "MRU" }
   ```

   Valores aceitos: `"FIFO"`, `"LRU"`, `"MRU"`.

3. **Fluxo de leitura**

   * Se o texto estiver no cache → **cache hit** (retorno rápido);
   * Caso contrário → carrega de `texts/<n>.txt`, aplica a política de reposição se necessário (**cache miss**), e imprime;
   * O tempo de operação é medido (ms) e exibido no terminal.

---

## 🧪 Modo de **simulação** (comparação entre algoritmos)

Para entrar:

```
Número do texto: -1
```

O script `simulation/simulator.py` executa **200 solicitações** por padrão de sorteio e por algoritmo, gerando **gráficos comparativos** em `docs/`.

### Padrões de sorteio implementados

* **Aleatório puro** — `random.randint(1, 100)`
* **Poisson** — tendência a repetir valores: `np.random.poisson(50) % 100 + 1`
* **Ponderado (43%)** — textos **30–40** têm **43% de chance**; os demais dividem **57%**

### Algoritmos comparados

* **FIFO** — First-In, First-Out
* **LRU** — Least Recently Used
* **MRU** — Most Recently Used (**algoritmo extra**, serve como o “não visto em aula”)

### Saída da simulação (em `docs/`)

* `*_hits_misses.png` — contagem de hits/misses
* `*_hit_rate.png` — taxa de acerto (%)
* `*_tempo.png` — tempo médio de acesso (ms)

> **Dica:** para simulações mais longas, aumente o range de iterações em `simulation/simulator.py` (ex.: `range(200)` → `range(500)`).

---

## 🧮 Métricas coletadas

| Métrica        | Descrição                                                           |
| -------------- | ------------------------------------------------------------------- |
| **Cache Hit**  | Texto solicitado já estava no cache                                 |
| **Cache Miss** | Texto precisou ser carregado do disco                               |
| **Tempo (ms)** | Duração por solicitação (carregamento + exibição), em milissegundos |

---

## 🧩 Algoritmos de substituição implementados

* **FIFO** (`algorithms/FIFO.py`) — remove o item mais antigo.
* **LRU** (`algorithms/LRU.py`) — remove o item **menos recentemente usado**.
* **MRU** (`algorithms/MRU.py`) — remove o item **mais recentemente usado** (opção extra).

> No **uso normal**, o algoritmo ativo é lido de `core/settings.json`.
> Na **simulação**, cada algoritmo é instanciado diretamente em `simulation/simulator.py`.

---

## ✅ Pré-requisitos

* **Python 3.10+** (recomendado 3.12)
* Pacotes:

  * `numpy` (listado em `requirements.txt`)
  * `matplotlib` (instale com `pip install matplotlib` se não estiver no requirements)

---

## 🧯 Troubleshooting (erros comuns)

* **`externally-managed-environment` ao instalar pacotes**
  Você está instalando fora de um **venv**. Crie e ative o venv (seção “Como executar”).

* **`ModuleNotFoundError: matplotlib`**
  Rode `pip install matplotlib` (além do `pip install -r requirements.txt`).

* **Algoritmo não encontrado na simulação**
  Confirme o dicionário de algoritmos em `simulation/simulator.py`. Exemplo:

  ```python
  from algorithms.FIFO import fifo_substituir
  from algorithms.LRU import lru_substituir
  from algorithms.MRU import mru_substituir

  algoritmos = {
      "FIFO": fifo_substituir,
      "LRU":  lru_substituir,
      "MRU":  mru_substituir,
  }
  ```

* **Capacidade do cache diferente do solicitado**
  Ajuste a variável de capacidade (ex.: `tamanho_maximo = 10`) no arquivo principal.

---

## 📚 O que o trabalho atende do enunciado

* 100 textos em disco (`texts/`) com tamanho mínimo exigido;
* Cache em memória com **capacidade máxima de 10 textos**;
* **Três algoritmos** (FIFO, LRU e **MRU** como “extra”);
* **Modo de simulação** com três padrões de sorteio (aleatório, Poisson, ponderado 43%);
* Coleta de **cache hit/miss** e **tempo**, com **gráficos** para tomada de decisão.

---

## 📄 Referências

* Materiais da disciplina: **Aula 7 — CPU Cache** e **Aula 8 — Cache e SO** (Prof. Frank Coelho de Alcântara).
* Textos: domínio público (ex.: Projeto Gutenberg).

---

> **Observação:** por solicitação do aluno, este README **não** inclui a descrição individual do que cada integrante do grupo realizou.
