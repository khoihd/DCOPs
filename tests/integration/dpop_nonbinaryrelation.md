# DPOP with a three-variable cost relation

Standalone integration script [dpop_nonbinaryrelation.py](dpop_nonbinaryrelation.py). The default pytest collection does not discover this file.

## [`dpop_nonbinaryrelation`](dpop_nonbinaryrelation.py#L55)

Runs three DPOP computations over numeric domains. In addition to the binary relations, a ternary relation charges the distance between the sum of the values and `10`.

The script accepts either `(6, 3, 1)` or `(7, 3, 0)` for `(x0, x1, x2)`. Both are explicitly accepted and any other assignment returns `1`.

This legacy script passes a variable directly to `DpopAlgo`. The current constructor takes a `ComputationDef` built from a pseudotree node.
