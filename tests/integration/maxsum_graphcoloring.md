# MaxSum on graph coloring with preferences

Standalone integration script [maxsum_graphcoloring.py](maxsum_graphcoloring.py). The default pytest collection does not discover this file.

## [`graph_coloring_with_prefs`](maxsum_graphcoloring.py#L102)

Builds a three-variable, two-color problem with adjacent-color penalties. Small costs favor particular colors, breaking the symmetry between otherwise equivalent colorings.

The test expects `x1=R, x2=G, x3=R`. It returns `0` for that coloring and `1` otherwise.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
