# DPOP on a three-variable coloring problem

Standalone integration script [dpop_graphcoloring_1.py](dpop_graphcoloring_1.py). The default pytest collection does not discover this file.

## [`dpop_graphcoloring_1`](dpop_graphcoloring_1.py#L53)

Sets up three color variables, constraints over their colors, and one agent per variable. The computations are connected explicitly in the search tree.

The expected result is `x0=R, x1=G, x2=B`. The script returns `0` for that assignment and `1` otherwise.

This legacy script passes a variable directly to `DpopAlgo`. The current constructor takes a `ComputationDef` built from a pseudotree node.
