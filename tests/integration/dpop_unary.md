# DPOP with a unary constraint

Standalone integration script [dpop_unary.py](dpop_unary.py). The default pytest collection does not discover this file.

## [`dpop_unary_constraint`](dpop_unary.py#L56)

Runs DPOP on a two-variable constraint network with a unary relation. This exercises a relation whose scope contains only one variable alongside the binary relation.

The accepted results are `x0=a, x1=b` and `x0=a, x1=c`. Each qualifies as success and returns `0`.

This legacy script passes a variable directly to `DpopAlgo`. The current constructor takes a `ComputationDef` built from a pseudotree node.
