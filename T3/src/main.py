import sys
from algs4_flow import FlowEdge, FlowNetwork, FordFulkerson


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
