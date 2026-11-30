"""Equitable defect D_k(G) = min Psi_k over types with <= k parts, minus r(k-r)."""


def psi(lam, k):
    l = list(lam) + [0] * (k - len(lam))
    return sum((k + 1 - 2 * (i + 1)) * l[i] for i in range(k))


def defects(T, n):
    """Return (chi, {k: D_k}) for chi <= k <= n, from the type set T of a graph on n vertices."""
    chi = min(len(t) for t in T)
    out = {}
    for k in range(chi, n + 1):
        q, r = divmod(n, k)
        out[k] = min(psi(t, k) for t in T if len(t) <= k) - r * (k - r)
    return chi, out
