# MaxSum smart lighting with colocated computations

Standalone integration script [maxsum_smartlights_multiplecomputationagent.py](maxsum_smartlights_multiplecomputationagent.py). The default pytest collection does not discover this file.

## [`maxsum_smartlights_multiplecomputationagent`](maxsum_smartlights_multiplecomputationagent.py#L48)

Models three lights with standalone unary cost factors, a scene factor, and a rule. Nine computations share three agents representing the physical light bulbs.

The test requires `l1=9, l2=5, l3=0, y1=5`. This is the expected assignment when factor and variable computations share an agent.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
