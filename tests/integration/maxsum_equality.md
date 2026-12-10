# MaxSum with an equality relation and noisy costs

Standalone integration script [maxsum_equality.py](maxsum_equality.py). The default pytest collection does not discover this file.

## [`maxsum_equality_noise`](maxsum_equality.py#L46)

Creates two light variables with the same base cost curve and adds noise to break ties. A ternary relation ties the scene variable `y1` to the sum of the two light values, and the scene’s own cost favors `5`.

The test accepts any pair of light values adding to `5`, provided `y1=5`. It returns `0` if both conditions hold and `1` otherwise.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
