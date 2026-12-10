# DPOP on the Petcu thesis example

Standalone integration script [dpop_PetcuThesisp56.py](dpop_PetcuThesisp56.py). The default pytest collection does not discover this file.

## [`dpop_petcu`](dpop_PetcuThesisp56.py#L60)

Builds the four-variable tree from page 56 of the thesis. The three edges have binary cost tables. The script places each variable computation on its own agent and wires the parent and child relationships explicitly.

The run returns `0` for the known assignment `x0=a, x1=c, x2=b, x3=a` and `1` for any other assignment.

This legacy script passes a variable directly to `DpopAlgo`. The current constructor takes a `ComputationDef` built from a pseudotree node.
