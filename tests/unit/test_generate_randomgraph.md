# Random-graph generator

Checks graph and relation construction, generator options, and seeded reproducibility. [test_generate_randomgraph.py](test_generate_randomgraph.py)

Run with `uv run python -m pytest tests/unit/test_generate_randomgraph.py`.

## Tests

### [`test_generate_connected_random_graph`](test_generate_randomgraph.py#L15)

Captures `generate_connected_random_graph(10, 0.5, Random(12))` in `graph`.

Checks that the length of `graph.nodes` equals `10` and `nx.is_connected(graph)` evaluates to true.

### [`test_random_graph_constraints_use_costs_in_range`](test_generate_randomgraph.py#L22)

Captures `generate_random_graph_dcop(5, 3, 0.8, 'min', random_generator=Random(12))` in `dcop`.

The test checks the following.

- `dcop.objective` equals `'min'`.
- The length of `dcop.variables` equals `5`.
- The length of `dcop.agents` equals `5`.
- `dcop.agents['a00'].capacity` equals `999`.
- For each `constraint` in `dcop.constraints.values()`, for each `value1` in `variable1.domain`, for each `value2` in `variable2.domain`, `0` is at most `cost` and `cost` is at most `9`.

### [`test_random_graph_can_skip_agents`](test_generate_randomgraph.py#L39)

Captures `generate_random_graph_dcop(5, 3, 0.8, 'max', no_agents=True, random_generator=Random(12))` in `dcop`.

Checks that `dcop.objective` equals `'max'` and `dcop.agents` equals an empty mapping.

### [`test_random_graph_capacity_can_be_overridden`](test_generate_randomgraph.py#L48)

Captures `generate_random_graph_dcop(5, 3, 0.8, 'min', random_generator=Random(12), capacity=42)` in `dcop`.

Checks that `dcop.agents['a00'].capacity` equals `42`.

### [`test_seed_makes_random_graph_generation_reproducible`](test_generate_randomgraph.py#L56)

Captures `generate_random_graph_dcop(5, 3, 0.8, 'min', random_generator=Random(12))` in `dcop1` and captures `generate_random_graph_dcop(5, 3, 0.8, 'min', random_generator=Random(12))` in `dcop2`.

Checks that `dcop_yaml(dcop1)` equals `dcop_yaml(dcop2)`.

### [`test_random_graph_rejects_impossible_connected_graph`](test_generate_randomgraph.py#L67)

Checks that `generate_random_graph_dcop(2, 3, 0, 'min', random_generator=Random(12))` raises `ValueError`.

### [`test_random_graph_failure_recommends_better_parameters`](test_generate_randomgraph.py#L72)

Checks that `generate_connected_random_graph(10, 0.01, Random(12), max_attempts=1)` raises `ValueError`.

Captures `str(excinfo.value)` in `message`.
Checks that `message` contains `'Try p_edge >= 0.43'` and `message` contains `'or variables_count >= 878'`.

### [`test_random_graph_parameter_recommendations`](test_generate_randomgraph.py#L81)

Checks that `recommended_p_edge(100)` is approximately `0.066` using the tolerance in `pytest.approx(0.066, abs=0.001)` and `recommended_variables_count(0.02)` equals `400`.
