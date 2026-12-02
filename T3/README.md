# T3 — Fluxo Máximo: CSES 1711 Distinct Routes

- **Disciplina:** Resolução de Problemas com Grafos
- **Professor:** Prof. Me Ricardo Carubbi
- **Problema:** [CSES 1711 — Distinct Routes](https://cses.fi/problemset/task/1711)
- **Integrantes:** Pedro Alberto (e grupo)
- **Linguagem:** Python 3

## 1. Resumo do problema e modelagem

Um jogo possui `n` salas (`2 ≤ n ≤ 500`) conectadas por `m` teletransportadores de mão única (`1 ≤ m ≤ 1000`). Cada teletransportador pode ser usado **no máximo uma vez**. O objetivo é encontrar o número máximo `k` de rotas aresta-disjuntas da sala `1` até a sala `n` e imprimir cada uma dessas `k` rotas.

- **Vértices:** salas `1..n`, com fonte `s = 1` e sorvedouro `t = n`.
- **Arestas:** teletransportadores dirigidos `(a, b)` com **capacidade unitária `1`**.
- **Equivalência:** pelo Teorema do Fluxo Máximo e Corte Mínimo (e integralidade das capacidades), o fluxo máximo de `1` até `n` é exatamente `k`.

## 2. Algoritmo e implementação de referência

Utilizamos o algoritmo de **Edmonds-Karp** (Ford-Fulkerson com BFS), portado fielmente da biblioteca da disciplina (`algs4-java`: `FlowEdge`, `FlowNetwork` e `FordFulkerson`) para Python 3 em [src/algs4_flow.py](src/algs4_flow.py).

### Alterações e justificativas

| Elemento | Adaptação para o CSES 1711 | Justificativa |
| --- | --- | --- |
| Porte `algs4-java` → Python 3 | `FlowEdge`, `FlowNetwork`, `FordFulkerson` em `algs4_flow.py` | A versão `algs4-py` não possui as classes de fluxo máximo |
| Capacidades inteiras (`int`) | Uso de `int` em vez de ponto flutuante | Evita erros de precisão e permite checar `flow() == 1` diretamente |
| Reconstrução de caminhos (`extract_path`) | Travessia de `1` até `n` filtrando `from_vertex() == curr` e `flow() == 1` | A `FordFulkerson` da `algs4` calcula apenas o valor do fluxo e o corte mínimo |
| Controle de arestas consumidas (`used_edges`) | Conjunto de `id(edge)` já utilizados | Evita reutilização de arestas entre rotas e suporta arestas paralelas |

## 3. Correção esperada, complexidade e casos especiais

- **Correção:** a BFS garante caminhos aumentantes mínimos; como todas as capacidades são `1`, cada aumento envia `1` unidade de fluxo e a decomposição final extrai `k` rotas aresta-disjuntas válidas.
- **Complexidade:** `O(V · E²)` no pior caso (ou `O(k · E)` em redes unitárias, `k ≤ E`), com espaço `O(V + E)`. Para `n ≤ 500` e `m ≤ 1000`, executa bem abaixo de `1.00 s`.
- **Casos especiais tratados:** ausência de caminho (`k = 0`), arestas paralelas entre o mesmo par `(a, b)` e cancelamento de fluxo via aresta reversa no grafo residual.

## 4. Execução

```bash
python3 T3/src/main.py < T3/dados/casos-de-teste.txt
```

Para submissão em juiz online (arquivo único), utilize [src/submit.py](src/submit.py).

## 5. Evidência do `Accepted`

- [evidencias/accepted.png](evidencias/accepted.png)

## 6. Declaração de uso de IA

Ferramentas de IA foram utilizadas como apoio na estruturação dos marcos de acompanhamento, no porte das classes de fluxo da `algs4-java` para Python 3 e na validação de casos de teste. Todos os artefatos foram revisados, testados e compreendidos pelos integrantes.
