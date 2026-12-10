# MaxSum coloring with unary costs

Standalone integration script [maxsum_graphcoloring_with_costs.py](maxsum_graphcoloring_with_costs.py). The default pytest collection does not discover this file.

## [`graph_coloring_pb`](maxsum_graphcoloring_with_costs.py#L84)

Uses two variables with different color domains, an all-different constraint, and a unary cost table for each variable. This creates a tradeoff between selecting the cheapest color and avoiding a conflict.

The assignment `x1=1, x2=2` returns `0`. Any other assignment returns `1`.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
