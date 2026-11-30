"""Integer partitions and transfers (dominance order)."""


def partitions(n, maxpart=None):
    """Yield the partitions of n (weakly decreasing tuples) with parts <= maxpart."""
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - p, p):
            yield (p,) + rest


def transfers(lam):
    """All partitions obtained from lam by one transfer: lam_i -> lam_i - 1, lam_j -> lam_j + 1
    with lam_i >= lam_j + 2 (lam_j may be a new zero part). Each lies strictly below lam
    in the dominance order, and they generate the dominance down-set of lam."""
    l = list(lam) + [0]
    out = set()
    for i in range(len(l)):
        for j in range(len(l)):
            if l[i] - l[j] >= 2:
                m = l[:]
                m[i] -= 1
                m[j] += 1
                out.add(tuple(sorted((x for x in m if x > 0), reverse=True)))
    return out


def contained(q, s):
    """Young-diagram containment q <= s (both sorted decreasingly)."""
    return len(q) <= len(s) and all(a <= b for a, b in zip(q, s))


def first_non_closed_witness(S):
    """Return (lam, mu) with lam in S, mu a transfer of lam, mu not in S; or None."""
    for lam in S:
        for mu in transfers(lam):
            if mu not in S:
                return lam, mu
    return None
