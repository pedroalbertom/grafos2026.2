# Marco 4 — Adaptação e integração

## 1. Integração com a biblioteca `algs4`

Como a versão Python da biblioteca da disciplina (`algs4-py`) não possui os módulos de fluxo máximo, foi realizado o porte fiel para Python 3 das três classes da versão Java (`algs4-java`) em [algs4_flow.py](file:///home/pedro/Documents/faculdade/Grafos/grafos2026.2/T3/src/algs4_flow.py):

- `FlowEdge` (baseada em `algs4-java/algs4/FlowEdge.java`): representa uma aresta capacitada com fluxo atual e acesso à capacidade residual nos dois sentidos;
- `FlowNetwork` (baseada em `algs4-java/algs4/FlowNetwork.java`): representa a rede de fluxo por lista de adjacência, adicionando cada `FlowEdge` nas listas dos dois extremos;
- `FordFulkerson` (baseada em `algs4-java/algs4/FordFulkerson.java`): implementa o algoritmo de **Edmonds-Karp** (Ford-Fulkerson com BFS via `collections.deque`) para calcular o fluxo máximo de `s` até `t`.

A solução principal em [main.py](file:///home/pedro/Documents/faculdade/Grafos/grafos2026.2/T3/src/main.py) importa e utiliza diretamente essas três classes.

## 2. Alterações e adaptações para o CSES 1711

| Elemento | Adaptação realizada | Justificativa |
| --- | --- | --- |
| Capacidades inteiras (`int`) | `FlowEdge` e `FordFulkerson` usam `int` em vez de `double`/`float` | Evita imprecisões de ponto flutuante e simplifica a verificação exata de fluxo saturado (`flow == 1`) |
| Capacidade unitária | Cada teletransportador `(a, b)` é inserido como `FlowEdge(a, b, 1)` | Garante que cada teletransportador seja utilizado no máximo uma vez |
| Reconstrução das rotas (`extract_path`) | Adicionada fora da `algs4`: percorre `network.adj(curr)` filtrando `edge.from_vertex() == curr` e `edge.flow() == 1` | A `FordFulkerson` original calcula apenas o valor do fluxo máximo e o corte mínimo, não os caminhos; filtrar por `from_vertex() == curr` evita seguir arestas no sentido reverso |
| Conjunto `used_edges` (`id(edge)`) | Marca cada `FlowEdge` já consumida na reconstrução | Impede reutilização de arestas em múltiplas rotas e suporta corretamente arestas paralelas |

## 3. Dependências

- **Linguagem:** Python 3.
- **Bibliotecas:** apenas biblioteca padrão (`collections.deque` e `sys`) + módulo local [algs4_flow.py](file:///home/pedro/Documents/faculdade/Grafos/grafos2026.2/T3/src/algs4_flow.py).

## 4. Execução reproduzível

Com a instância de teste salva em [casos-de-teste.txt](file:///home/pedro/Documents/faculdade/Grafos/grafos2026.2/T3/dados/casos-de-teste.txt):

```bash
python3 T3/src/main.py < T3/dados/casos-de-teste.txt
```

Saída obtida:

```text
2
3
1 2 6
4
1 3 4 6
```
