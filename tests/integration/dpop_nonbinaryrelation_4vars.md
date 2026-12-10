# DPOP with four variables and non-binary relations

Standalone integration script [dpop_nonbinaryrelation_4vars.py](dpop_nonbinaryrelation_4vars.py). The default pytest collection does not discover this file.

## [`dpop_nonbinaryrelation_4vars`](dpop_nonbinaryrelation_4vars.py#L55)

Builds a four-variable problem with non-binary relations, gives each variable its own DPOP agent, and runs the manually wired computation tree.

The exact assignment `x0=4, x1=3, x2=0, x3=3` returns `0`. Any other result returns `1`.

This legacy script passes a variable directly to `DpopAlgo`. The current constructor takes a `ComputationDef` built from a pseudotree node.
