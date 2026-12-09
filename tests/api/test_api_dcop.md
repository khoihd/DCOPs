# Building a graph-coloring DCOP through the API

Builds a three-variable graph-coloring problem and checks variable registration, constraint scopes, and costs. [test_api_dcop.py](test_api_dcop.py)

Run with `uv run --locked python -m pytest tests/api/test_api_dcop.py`.

## Tests

### [`test_api_dcop_graph_coloring`](test_api_dcop.py#L43)

- The test creates `DCOP('test', 'min')` and passes `v1`, `v2`, and `v3` as candidates to the first `+=`. It checks that the DCOP registers only `v1`, which `cost_1` references, and its `color` domain.
- After adding all five constraints, the test checks the complete variable and domain mappings and verifies that the constraint names are exactly `cost_1`, `cost_2`, `cost_3`, `c1`, and `c2`. A separate assertion checks each constraint’s set of variable names.
- Each unary constraint uses one variable. `cost_1` prefers `R` for `v1`, while `cost_2` and `cost_3` prefer `G` for `v2` and `v3`. The test checks a cost of `-0.1` for each preferred color and `0.1` for the other color.
- `c1` uses `v1` and `v2`, and `c2` uses `v2` and `v3`. The test checks that each edge costs `1` for matching colors and `0` for different colors.
