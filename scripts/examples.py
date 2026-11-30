"""Examples in the paper: K_{1,3} u K_3 (Example 3.5), K_{1,3} u K_1, K_{3,3}, stars, K_{5,1,1,1}."""
import networkx as nx
from nicelocality.graphs import types, is_nice
from nicelocality.defect import defects
from nicelocality.locality import locality

G = nx.disjoint_union(nx.star_graph(3), nx.complete_graph(3))
print("K13 u K3: nice", is_nice(G), "defects", defects(types(G), 7))
H = nx.disjoint_union(nx.star_graph(3), nx.empty_graph(1))
print("K13 u K1: nice", is_nice(H), "ell", locality(H))
print("K33 defects", defects(types(nx.complete_bipartite_graph(3, 3)), 6))
print("K5111 defects", defects(types(nx.complete_multipartite_graph(5, 1, 1, 1)), 8))
for m in range(2, 11):
    chi, D = defects(types(nx.star_graph(m)), m + 1)
    f = {}
    for k in D:
        a, b = divmod(m, k - 1)
        q, r = divmod(m + 1, k)
        f[k] = b * (k - 1 - b) + (m - k + 1) - r * (k - r)
    print(f"K_1,{m}: Proposition 3.4 formula agrees: {f == D}")
