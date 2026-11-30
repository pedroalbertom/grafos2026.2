from collections import deque
import sys


class Edge:
    def __init__(self, to: int, rev: int, cap: int, is_original: bool) -> None:
        self.to = to
        self.rev = rev
        self.cap = cap
        self.is_original = is_original
        self.used = False


# adiciona uma aresta de u à v com capacidade 1 e uma aresta residual de v à u com
# capacidade 0
def add_edge(adj: list[list[Edge]], u: int, v: int) -> None:
    fwd = Edge(v, len(adj[v]), 1, True)
    bwd = Edge(u, len(adj[u]), 0, False)
    adj[u].append(fwd)
    adj[v].append(bwd)


# calcula o fluxo máximo de src até dst usando BFS (edmonds-karp)
def edmonds_karp(adj: list[list[Edge]], src: int, dst: int, n: int) -> int:
    max_flow = 0
    while True:
        # inicializar estruturas para o BFS
        # guarda o vertice U pai do vertice V
        vertex_parent_vertex = [-1] * (n + 1)
        # guarda o indice da aresta para o pai
        vertex_parent_edge = [-1] * (n + 1)

        # define o pai atual da fonte como ele mesmo
        vertex_parent_vertex[src] = src
        queue = deque([src])

        # realizar BFS enquanto nao chegar no dst e a fila nao estiver vazia
        while queue and vertex_parent_vertex[dst] == -1:
            # pegar proximo vertice na fila
            curr_vertex = queue.popleft()

            # iterar sobre as arestas adjacentes
            for idx, parent_edge in enumerate(adj[curr_vertex]):
                # se o destino da aresta ja foi visitado ou a capacidade for zero, ignorar
                if vertex_parent_vertex[parent_edge.to] != -1 or parent_edge.cap == 0:
                    continue

                # definir pai do destino como o vertice atual e aresta atual
                vertex_parent_vertex[parent_edge.to] = curr_vertex
                vertex_parent_edge[parent_edge.to] = idx
                queue.append(parent_edge.to)

        # se o vertice destino nao foi alcançado, acabou - fluxo maximo zero
        if vertex_parent_vertex[dst] == -1:
            break

        # percorrer o caminho ate o destino ao contrario (dst -> src)
        # e reduzir capacidade das arestas utilizadas (aumentando tambem
        # a capacidade das arestas reversas)
        curr_vertex = dst
        while curr_vertex != src:
            parent_vertex = vertex_parent_vertex[curr_vertex]
            parent_edge = adj[parent_vertex][vertex_parent_edge[curr_vertex]]

            # reduz capacidade da aresta
            parent_edge.cap -= 1
            # aumenta capacidade da aresta reversa
            adj[curr_vertex][parent_edge.rev].cap += 1

            # pai agora é o novo vertice atual
            curr_vertex = parent_vertex

        # fluxo maximo += 1 (pois ha um caminho aumentador)
        max_flow += 1

    return max_flow


# reconstroi um caminho de src até dst usando arestas saturadas
def extract_path(adj: list[list[Edge]], src: int, dst: int) -> list[int]:
    path = [src]
    curr = src
    while curr != dst:
        for edge in adj[curr]:
            if edge.is_original and edge.cap == 0 and not edge.used:
                edge.used = True
                curr = edge.to
                path.append(curr)
                break
    return path


def main() -> None:
    # abrir dataset ou usar stdin como um
    if len(sys.argv) > 1:
        dataset = open(sys.argv[1])
    else:
        dataset = sys.stdin

    # obter numero de vertices e arestas
    vertex_count, edge_count = map(int, dataset.readline().split(" "))

    # criar lista de adjacencias
    adj: list[list[Edge]] = [[] for _ in range(vertex_count + 1)]
    for _ in range(edge_count):
        a, b = (int(x) for x in dataset.readline().split())
        add_edge(adj, a, b)

    max_flow = edmonds_karp(adj, 1, vertex_count, vertex_count)
    out = [str(max_flow)]
    for _ in range(max_flow):
        path = extract_path(adj, 1, vertex_count)
        out.append(str(len(path)))
        out.append(" ".join(map(str, path)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
