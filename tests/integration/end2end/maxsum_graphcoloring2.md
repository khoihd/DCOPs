# End-to-end example with ten coloring variables

Standalone integration script [maxsum_graphcoloring2.py](maxsum_graphcoloring2.py). The default pytest collection does not discover this file.

## Scenario

Loads an embedded ten-variable graph-coloring fixture with two colors, small independent noise on each variable, and equality penalties on graph edges. It builds, distributes, and deploys a factor graph and asks the runner for a result with a ten-second limit.

The script prints the assignment without checking the returned cost, a particular coloring, or solver status.

The script imports older deployment and synchronous-run helpers that are absent from the current infrastructure modules.
