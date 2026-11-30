"""Locality number ell(G) of a nice graph (see the paper for the definition)."""
import itertools
import networkx as nx
from .graphs import types


def stable_partitions_bitmask(G):
    n = G.number_of_nodes()
    adj = [0] * n
    for u, v in G.edges():
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    parts = []

    def rec(i, blocks):
        if i == n:
            parts.append(list(blocks))
            return
        for k in range(len(blocks)):
            if not adj[i] & blocks[k]:
                blocks[k] |= 1 << i
                rec(i + 1, blocks)
                blocks[k] &= ~(1 << i)
        blocks.append(1 << i)
        rec(i + 1, blocks)
        blocks.pop()

    rec(0, [])
    return parts


def locality(G, tmax=None):
    """Least t such that every transfer between two blocks can be realised with at most t-2
    helper blocks; 1 if no transfer occurs; None if some transfer needs more than tmax-2
    helpers (in particular if G is not nice and tmax is None, the search is unbounded)."""
    G = nx.convert_node_labels_to_integers(G)
    n = G.number_of_nodes()
    memo = {}

    def T(mask):
        if mask not in memo:
            memo[mask] = types(G.subgraph([i for i in range(n) if mask >> i & 1]))
        return memo[mask]

    need = 1
    for P in stable_partitions_bitmask(G):
        sz = [bin(b).count("1") for b in P]
        m = len(P)
        for i in range(m):
            for j in range(m):
                if i == j or sz[i] < sz[j] + 2:
                    continue
                others = [x for x in range(m) if x not in (i, j)]
                limit = len(others) if tmax is None else min(len(others), tmax - 2)
                found = None
                for r in range(0, limit + 1):
                    for C in itertools.combinations(others, r):
                        U = P[i] | P[j]
                        for c in C:
                            U |= P[c]
                        want = tuple(sorted([sz[i] - 1, sz[j] + 1] + [sz[c] for c in C], reverse=True))
                        if want in T(U):
                            found = r
                            break
                    if found is not None:
                        break
                if found is None:
                    return None
                need = max(need, found + 2)
    return need


def T_j(j):
    """The threshold graph T_j: a_0..a_j independent, b_1..b_j a clique, b_t ~ a_i iff i <= t."""
    G = nx.Graph()
    G.add_node("a0")
    for t in range(1, j + 1):
        prev = list(G.nodes())
        G.add_node(f"a{t}")
        G.add_edges_from((f"b{t}", x) for x in prev + [f"a{t}"])
    return G
