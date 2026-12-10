# GH-CGDP computation distribution

Checks greedy computation placement on a factor graph with the cost and capacity inputs from each fixture. [test_distribution_gh_cgdp.py](test_distribution_gh_cgdp.py)

Run with `uv run python -m pytest tests/unit/test_distribution_gh_cgdp.py`.

## Tests

### [`test_candidate_hosts_uses_remaining_capacity`](test_distribution_gh_cgdp.py#L47)

Creates `computation` with `ComputationNode('c')` and captures `candidate_hosts(computation, 5, agents, _communication_load, {}, {'a1': 4, 'a2': 5})` in `candidates`.

Checks that `[agent.name for _, agent in candidates]` equals `['a2']`.

### [`test_distribute_rejects_fixed_computation_over_capacity`](test_distribution_gh_cgdp.py#L66)

Creates `computation_graph` with `ComputationGraph(nodes=[ComputationNode('c')])` and sets `agents` to `[AgentDef('a1', capacity=2, default_hosting_cost=1, hosting_costs={'c': 0}), AgentDef('a2', capacity=10, default_hosting_cost=1)]`.

Checks that `distribute(computation_graph, agents, memory_footprint_estimate=_memory_footprint, communication_load=_communication_load)` raises `ImpossibleDistributionException` with a message matching `'Not enough capacity'`.
