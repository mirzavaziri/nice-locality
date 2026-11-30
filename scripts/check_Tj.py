"""Lemma 5.4 (types of T_j), Lemma 5.5 (niceness) and Theorem 5.6 (ell(T_j) = j+1)."""
import itertools
from nicelocality.graphs import types, is_nice
from nicelocality.partitions import partitions
from nicelocality.locality import locality, T_j

for j in range(1, 8):
    G = T_j(j)
    ok = set(types(G)) == {l for l in partitions(2 * j + 1) if len(l) >= j + 1}
    print(f"j={j}: T(T_j) = partitions of {2*j+1} with >= {j+1} parts: {ok}")
for j in range(1, 7):
    G = T_j(j)
    A = [f"a{i}" for i in range(j + 1)]
    bad = sum(not is_nice(G.subgraph([v for v in G if v not in D]))
              for r in range(j + 2) for D in itertools.combinations(A, r))
    print(f"j={j}: subgraphs T_j minus a-vertices that are not nice: {bad}")
for j in range(1, 7):
    print(f"j={j}: n={2*j+1}, ell(T_j)={locality(T_j(j))}")
