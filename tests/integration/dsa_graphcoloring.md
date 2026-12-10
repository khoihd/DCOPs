# DSA graph-coloring benchmark

Standalone integration script [dsa_graphcoloring.py](dsa_graphcoloring.py). The default pytest collection does not discover this file.

## [`graph_coloring_with_prefs`](dsa_graphcoloring.py#L70)

One trial runs DSA on three red-or-green variables with preferences. A trial counts as successful when it selects `x1=R, x2=G, x3=R`. The repetition helper divides successful trials by the run count and returns that rate.

`run_test` requests 100 trials with variant `B` and probability `0.5`. The script entry point requests 1,000 trials for each variant and probability pair in the grid. The current placement helper hardcodes variant `A` and does not forward the probability, so the benchmark labels do not reflect the actual computation settings. The suite runner treats the returned rate as a status code, where only `0` counts as success.

This legacy script references `synchronous_single_run`, which the current runtime does not expose.
