from collections import deque
import sys


class FlowEdge:
    """Aresta capacitada de uma rede de fluxo (baseada em algs4/FlowEdge.java)."""

    def __init__(self, v: int, w: int, capacity: int) -> None:
        self._v = v
        self._w = w
        self._capacity = capacity
        self._flow = 0

    def from_vertex(self) -> int:
        return self._v

    def to_vertex(self) -> int:
        return self._w

    def capacity(self) -> int:
        return self._capacity

    def flow(self) -> int:
        return self._flow

    def other(self, vertex: int) -> int:
        if vertex == self._v:
            return self._w
        if vertex == self._w:
            return self._v
        raise ValueError(f"Vértice inválido: {vertex}")

    def residual_capacity_to(self, vertex: int) -> int:
        if vertex == self._v:
            return self._flow
        if vertex == self._w:
            return self._capacity - self._flow
        raise ValueError(f"Vértice inválido: {vertex}")

    def add_residual_flow_to(self, vertex: int, delta: int) -> None:
        if vertex == self._v:
            self._flow -= delta
        elif vertex == self._w:
            self._flow += delta
        else:
            raise ValueError(f"Vértice inválido: {vertex}")


class FlowNetwork:
    """Rede de fluxo dirigida (baseada em algs4/FlowNetwork.java)."""

    def __init__(self, v_count: int) -> None:
        self._v_count = v_count
        self._e_count = 0
        self._adj: list[list[FlowEdge]] = [[] for _ in range(v_count)]

    def v(self) -> int:
        return self._v_count

    def e(self) -> int:
        return self._e_count

    def add_edge(self, edge: FlowEdge) -> None:
        v = edge.from_vertex()
        w = edge.to_vertex()
        self._adj[v].append(edge)
        self._adj[w].append(edge)
        self._e_count += 1

    def adj(self, v: int) -> list[FlowEdge]:
        return self._adj[v]


class FordFulkerson:
    """Algoritmo de Ford-Fulkerson com BFS / Edmonds-Karp (baseado em algs4/FordFulkerson.java)."""

    def __init__(self, network: FlowNetwork, s: int, t: int) -> None:
        self._v_count = network.v()
        self._value = 0
        self._marked: list[bool] = [False] * self._v_count
        self._edge_to: list[FlowEdge | None] = [None] * self._v_count

        while self._has_augmenting_path(network, s, t):
            bottle = float("inf")
            v = t
            while v != s:
                edge = self._edge_to[v]
                assert edge is not None
                bottle = min(bottle, edge.residual_capacity_to(v))
                v = edge.other(v)

            v = t
            while v != s:
                edge = self._edge_to[v]
                assert edge is not None
                edge.add_residual_flow_to(v, int(bottle))
                v = edge.other(v)

            self._value += int(bottle)

    def value(self) -> int:
        return self._value

    def in_cut(self, v: int) -> bool:
        return self._marked[v]

    def _has_augmenting_path(self, network: FlowNetwork, s: int, t: int) -> bool:
        self._edge_to = [None] * self._v_count
        self._marked = [False] * self._v_count

        queue = deque([s])
        self._marked[s] = True
        while queue and not self._marked[t]:
            v = queue.popleft()
            for edge in network.adj(v):
                w = edge.other(v)
                if edge.residual_capacity_to(w) > 0 and not self._marked[w]:
                    self._edge_to[w] = edge
                    self._marked[w] = True
                    queue.append(w)

        return self._marked[t]


def extract_path(network: FlowNetwork, s: int, t: int, used_edges: set[int]) -> list[int]:
    """Reconstrói um caminho aresta-disjunto de s até t consumindo arestas com fluxo 1."""
    path = [s]
    curr = s
    while curr != t:
        for edge in network.adj(curr):
            if (
                edge.from_vertex() == curr
                and edge.flow() == 1
                and id(edge) not in used_edges
            ):
                used_edges.add(id(edge))
                curr = edge.to_vertex()
                path.append(curr)
                break
    return path


def main() -> None:
    data = sys.stdin.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    network = FlowNetwork(n + 1)
    for _ in range(m):
        a = int(next(it))
        b = int(next(it))
        network.add_edge(FlowEdge(a, b, 1))

    max_flow = FordFulkerson(network, 1, n)
    k = max_flow.value()

    used_edges: set[int] = set()
    out = [str(k)]
    for _ in range(k):
        path = extract_path(network, 1, n, used_edges)
        out.append(str(len(path)))
        out.append(" ".join(map(str, path)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
