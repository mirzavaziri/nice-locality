"""Stable partition types of graphs, niceness, coronas."""
from functools import lru_cache
import networkx as nx
from .partitions import partitions, contained, first_non_closed_witness


def types(G):
    """T(G): the set of partitions of |V(G)| that are block-size multisets of
    partitions of V(G) into independent sets."""
    nodes = list(G.nodes())
    idx = {v: i for i, v in enumerate(nodes)}
    adj = [0] * len(nodes)
    for u, v in G.edges():
        adj[idx[u]] |= 1 << idx[v]
        adj[idx[v]] |= 1 << idx[u]

    @lru_cache(maxsize=None)
    def rec(mask):
        if mask == 0:
            return frozenset([()])
        low = (mask & -mask).bit_length() - 1
        rest = mask & ~(1 << low)
        out = set()

        def gen(cand, chosen, size):
            if cand == 0:
                for t in rec(rest & ~chosen):
                    out.add(tuple(sorted(t + (size,), reverse=True)))
                return
            b = (cand & -cand).bit_length() - 1
            c2 = cand & ~(1 << b)
            gen(c2, chosen, size)
            gen(c2 & ~adj[b], chosen | (1 << b), size + 1)

        gen(rest & ~adj[low], 0, 1)
        return frozenset(out)

    return rec((1 << len(nodes)) - 1)


def is_nice(G=None, T=None):
    T = types(G) if T is None else T
    return first_non_closed_witness(T) is None


def corona(G):
    """G o K1: a pendant vertex (v,'p') attached to every vertex v."""
    H = G.copy()
    for v in list(G.nodes()):
        H.add_edge(v, (v, "p"))
    return H


def corona_types_from_T(T, n):
    """Theorem 3.1: T(G o K1) = {s |- 2n : s_1 <= n, s contains some q in T(G)}."""
    mins = [q for q in T if not any(r != q and contained(r, q) for r in T)]
    return {s for s in partitions(2 * n, n) if any(contained(q, s) for q in mins)}
