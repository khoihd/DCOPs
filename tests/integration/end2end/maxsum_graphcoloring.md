# End-to-end example with three coloring variables

Standalone integration script [maxsum_graphcoloring.py](maxsum_graphcoloring.py). The default pytest collection does not discover this file.

## Scenario

Loads an embedded YAML problem with three variables and five agents, builds a factor graph, distributes its nodes one per agent, deploys the computations, and prints the returned assignment. The input’s variable costs favor `v1=R, v2=G, v3=R`.

The script exercises the pipeline at module scope. It contains no assertion about the printed result.

The script imports older deployment and synchronous-run helpers that are absent from the current infrastructure modules.
