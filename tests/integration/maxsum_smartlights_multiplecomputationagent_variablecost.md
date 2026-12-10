# MaxSum smart lighting with costs on variables

Standalone integration script [maxsum_smartlights_multiplecomputationagent_variablecost.py](maxsum_smartlights_multiplecomputationagent_variablecost.py). The default pytest collection does not discover this file.

## [`maxsum_smartlights_multiplecomputationagent_costvariable`](maxsum_smartlights_multiplecomputationagent_variablecost.py#L47)

Models the cost of each light directly on its variable. Several computations still share agents, and the scene relation and rule constrain the resulting brightness and light settings.

The test requires `l1=9, l2=5, l3=0, y1=5`, the same expected assignment as the standalone cost-factor scenario.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
