# Random-graph generator

Checks graph and relation construction, generator options, and seeded reproducibility. [test_generate_randomgraph.py](test_generate_randomgraph.py)

Run with `uv run python -m pytest tests/dcop_cli/test_generate_randomgraph.py`.

## Tests

### [`test_generate_random_graph`](test_generate_randomgraph.py#L7)

Captures `run_generate_output(seed=12)` in `output` and captures `load_dcop(output)` in `dcop`.

The test checks the following.

- The name of `dcop` equals `'RandomGraph_6_3_0.7'`.
- `dcop.objective` equals `'min'`.
- The length of `dcop.variables` equals `6`.
- The length of `dcop.agents` equals `6`.
- `dcop.agents['a00'].capacity` equals `999`.

### [`test_capacity_can_be_overridden`](test_generate_randomgraph.py#L18)

Captures `run_generate_output(seed=12, capacity=42)` in `output` and captures `load_dcop(output)` in `dcop`.

Checks that `dcop.agents['a00'].capacity` equals `42`.

### [`test_seed_makes_random_graph_output_reproducible`](test_generate_randomgraph.py#L25)

Captures `run_generate_output(seed=12)` in `output1` and captures `run_generate_output(seed=12)` in `output2`.

Checks that `output1` equals `output2`.

### [`test_no_agents_skips_agents`](test_generate_randomgraph.py#L32)

Captures `run_generate_output(seed=12, no_agents=True)` in `output` and captures `load_dcop(output)` in `dcop`.

Checks that `dcop.agents` equals an empty mapping.
