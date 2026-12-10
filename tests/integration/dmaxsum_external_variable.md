# Dynamic MaxSum with an external Boolean variable

Standalone integration script [dmaxsum_external_variable.py](dmaxsum_external_variable.py). The default pytest collection does not discover this file.

## [`dmaxsum_external_variable`](dmaxsum_external_variable.py#L99)

Starts a four-variable graph-coloring problem on four local agents. The external variable `e1` starts false and controls whether the three-variable constraint `r1` is active. The script waits two seconds per iteration, reads the selected colors, and switches `e1` for the next iteration.

The total active relation cost must be zero in each of the five observations. When `e1` is false, only `r2` and `r3` are evaluated. When it is true, `r1` is included. The runner stops the agents and returns `1` at the first failure or `0` after a clean run.

The script uses older dynamic computation and runner interfaces. The active unit tests for dynamic computations live in [test_algorithms_dynamic_maxsum.md](../unit/test_algorithms_dynamic_maxsum.md).
