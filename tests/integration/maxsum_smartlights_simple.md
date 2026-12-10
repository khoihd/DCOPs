# MaxSum smart lighting baseline

Standalone integration script [maxsum_smartlights_simple.py](maxsum_smartlights_simple.py). The default pytest collection does not discover this file.

## [`maxsum_smartlights_simple`](maxsum_smartlights_simple.py#L47)

Models three controllable lights and one scene-brightness variable. The problem combines the scene relation, a target brightness rule, and a cost for each light.

The test requires `l1=9, l2=5, l3=0, y1=5`. A matching assignment returns `0`.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
