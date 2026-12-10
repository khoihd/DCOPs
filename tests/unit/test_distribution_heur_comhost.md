# Communication and hosting distribution heuristic

Checks computation placement when a heuristic considers communication and hosting costs. [test_distribution_heur_comhost.py](test_distribution_heur_comhost.py)

Run with `uv run python -m pytest tests/unit/test_distribution_heur_comhost.py`.

## Tests

### [`test_distribute_rebuilds_candidates_after_backtracking`](test_distribution_heur_comhost.py#L44)

- Creates `computation_graph` with `ComputationGraph(nodes=[ComputationNode('c_big'), ComputationNode('c_mid'), ComputationNode('c_small')])`.
- Captures `distribute(computation_graph, agents, memory_footprint_estimate=_memory_footprint, communication_load=_communication_load)` in `distribution`.

Checks that `distribution.agent_for('c_big')` equals `'a2'`, `distribution.agent_for('c_mid')` equals `'a1'`, and `distribution.agent_for('c_small')` equals `'a1'`.
