# MaxSum with one agent per factor or variable

Standalone integration script [maxsum_graphcoloring_separateagents.py](maxsum_graphcoloring_separateagents.py). The default pytest collection does not discover this file.

## [`run_test`](maxsum_graphcoloring_separateagents.py#L193)

Runs two scenarios using separate agents for factors and variables. The preferred-color case adds costs to break the symmetry. The no-preference case leaves multiple optimal colorings.

Both scenarios print the returned assignment. The runner returns `0` if both calls complete, with no assertion on the assignments.

- [`graph_coloring_with_prefs`](maxsum_graphcoloring_separateagents.py#L147) Runs the problem with small per-value preferences and prints the assignment.

- [`graph_coloring_no_prefs`](maxsum_graphcoloring_separateagents.py#L100) Runs the same graph without preferences and prints the assignment.

This legacy script uses the old `VariableAlgo` and `FactorAlgo` computation names and runner APIs.
