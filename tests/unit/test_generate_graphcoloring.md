# Graph-coloring generator

Checks generated variables, relations, modes, and repeatable random generation. [test_generate_graphcoloring.py](test_generate_graphcoloring.py)

Run with `uv run python -m pytest tests/unit/test_generate_graphcoloring.py`.

## Tests

### [`test_grid_graph_raises_with_invalide_size`](test_generate_graphcoloring.py#L14)

Checks that `generate_grid_graph(5)` raises `ValueError`.

### [`test_grid_graph`](test_generate_graphcoloring.py#L19)

Captures `generate_grid_graph(16)` in `graph`.

Checks that the length of `list(graph.nodes)` equals `16` and the length of `list(graph.edges)` equals `24`.

### [`test_generate_scale_free`](test_generate_graphcoloring.py#L25)

Captures `generate_scalefree_graph(10, 2, False, random.Random(0))` in `graph`.

Checks that the length of `graph.nodes` equals `10`.

### [`test_hard_constraints_use_objective_signed_value`](test_generate_graphcoloring.py#L35)

Tests a generated edge constraint under both minimization and maximization, with both intentional and table-based relations. Equal colors must incur the hard-constraint penalty with the sign appropriate to the objective. Different colors must cost zero in every case.

Runs for `False-min-999999`, `False-max--999999`, `True-min-999999`, and `True-max--999999`.
