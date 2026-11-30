# nice-locality

Code accompanying the paper

> M. Mirzavaziri and D. Yaqubi, *Equitable defect and the locality of nice graphs*.

The programs compute stable partition types, equitable defects and locality numbers of graphs, and reproduce every computation reported in the paper.

## Requirements

Python 3.8+ and `networkx`.

## Contents

| File | Purpose |
|---|---|
| `nicelocality/graphs.py` | stable partition types `T(G)` and niceness |
| `nicelocality/defect.py` | the equitable defect `D_k(G)` |
| `nicelocality/locality.py` | the locality number `ell(G)` and the graphs `T_j` |
| `scripts/census.py` | Table 1: all graphs on at most 8 vertices (about 2 minutes) |
| `scripts/check_Tj.py` | the types, niceness and locality of `T_j` |
| `scripts/examples.py` | the examples in the paper and the formula for stars |

## Usage

Run from the repository root:

```
python3 -m scripts.examples
python3 -m scripts.check_Tj
python3 -m scripts.census
```

## License

MIT. If you use this code, please cite the paper and the Zenodo archive (see `CITATION.cff`).
