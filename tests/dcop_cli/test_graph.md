# The graph CLI

Exercises computation-graph creation from the command line, including the reported topology and graph selection errors. [test_graph.py](test_graph.py)

Run with `uv run python -m pytest tests/dcop_cli/test_graph.py`.

## `GraphColoring1`

### [`test_pseudotree`](test_graph.py#L41)

Captures `run_graph('graph_coloring1.yaml', 'pseudotree')` in `result`.

The test checks the following.

- The `'nodes_count'` entry in `result` equals `3`.
- The `'edges_count'` entry in `result` equals `4`.
- The `'density'` entry in `result` equals `4 / (3 * 2)`.
- The `'is_connected'` entry in `result` evaluates to true.
- The `'components_count'` entry in `result` equals `1`.
- The `'cycles_count'` entry in `result` equals `0`.
- The `'diameter'` entry in `result` equals `2`.
- The `'roots_count'` entry in `result` equals `1`.
- The `'max_branching_factor'` entry in `result` equals `2`.

### [`test_factor_graph`](test_graph.py#L54)

Captures `run_graph('graph_coloring1.yaml', 'factor_graph')` in `result`.

The test checks the following.

- The `'nodes_count'` entry in `result` equals `5`.
- The `'edges_count'` entry in `result` equals `4`.
- The `'density'` entry in `result` equals `0.4`.
- The `'is_connected'` entry in `result` evaluates to true.
- The `'components_count'` entry in `result` equals `1`.
- The `'cycles_count'` entry in `result` equals `0`.
- The `'diameter'` entry in `result` equals `4`.
- The `'projected_edges_count'` entry in `result` equals `4`.
- The `'node_type_counts'` entry in `result` equals `{'FactorComputation': 2, 'VariableComputation': 3}`.

### [`test_constraints_hypergraph`](test_graph.py#L70)

Captures `run_graph('graph_coloring1.yaml', 'constraints_hypergraph')` in `result`.

The test checks the following.

- The `'nodes_count'` entry in `result` equals `3`.
- The `'edges_count'` entry in `result` equals `2`.
- The `'density'` entry in `result` equals `2 / 3`.
- The `'is_connected'` entry in `result` evaluates to true.
- The `'components_count'` entry in `result` equals `1`.
- The `'cycles_count'` entry in `result` equals `0`.
- The `'diameter'` entry in `result` equals `2`.
- The `'projected_edges_count'` entry in `result` equals `2`.

## `SecpSimple1`

### [`test_pseudotree`](test_graph.py#L84)

Captures `run_graph('secp_simple1.yaml', 'pseudotree')` in `result`.

Checks that the `'nodes_count'` entry in `result` equals `4`, the `'edges_count'` entry in `result` equals `12`, and the `'density'` entry in `result` equals `1`.

### [`test_factor_graph`](test_graph.py#L93)

Captures `run_graph('secp_simple1.yaml', 'factor_graph')` in `result`.

Checks that the `'nodes_count'` entry in `result` equals `6`, the `'edges_count'` entry in `result` equals `6`, and the `'density'` entry in `result` equals `2 * 6 / (6 * 5)`.

### [`test_constraints_hypergraph`](test_graph.py#L100)

Captures `run_graph('secp_simple1.yaml', 'constraints_hypergraph')` in `result`.

Checks that the `'nodes_count'` entry in `result` equals `4`, the `'edges_count'` entry in `result` equals `2`, and the `'density'` entry in `result` equals `1 / 3`.

## `RandomGraph`

### [`test_pseudotree`](test_graph.py#L109)

Captures `run_graph('random_graph_6_3_0.7.yaml', 'pseudotree')` in `result`.

Checks that the `'nodes_count'` entry in `result` equals `6`, the `'edges_count'` entry in `result` equals `28`, and the `'density'` entry in `result` equals `14 / 15`.

### [`test_factor_graph`](test_graph.py#L116)

Captures `run_graph('random_graph_6_3_0.7.yaml', 'factor_graph')` in `result`.

Checks that the `'nodes_count'` entry in `result` equals `20`, the `'edges_count'` entry in `result` equals `28`, and the `'density'` entry in `result` equals `28 / 190`.

### [`test_constraints_hypergraph`](test_graph.py#L123)

Captures `run_graph('random_graph_6_3_0.7.yaml', 'constraints_hypergraph')` in `result`.

Checks that the `'nodes_count'` entry in `result` equals `6`, the `'edges_count'` entry in `result` equals `14`, and the `'density'` entry in `result` equals `14 / 15`.
