# OILP-CGDP computation distribution

Checks communication-graph placement with an integer program and the placement returned for small fixtures. [test_distribution_oilp_cgdp.py](test_distribution_oilp_cgdp.py)

Run with `uv run python -m pytest tests/unit/test_distribution_oilp_cgdp.py`.

## Tests

### [`test_fixed_assignments_uses_unique_explicit_zero_hosting_cost`](test_distribution_oilp_cgdp.py#L48)

Captures `oilp_cgdp._fixed_assignments(['c1'], agents, _hosting_cost(agents))` in `fixed`.

Checks that `fixed` equals `{'c1': 'a1'}`.

### [`test_fixed_assignments_ignore_ambiguous_explicit_zero_hosting_costs`](test_distribution_oilp_cgdp.py#L61)

Captures `oilp_cgdp._fixed_assignments(['c1'], agents, _hosting_cost(agents))` in `fixed`.

Checks that `fixed` equals an empty mapping.

### [`test_ilp_cgdp_returns_all_fixed_assignments_without_solver`](test_distribution_oilp_cgdp.py#L74)

- Replaces `oilp_cgdp.GLPK_CMD` with `fail_if_solver_is_used`.
- Creates `computation_graph` with `ComputationGraph(nodes=[ComputationNode('c1'), ComputationNode('c2')])`.
- Captures `oilp_cgdp.ilp_cgdp(computation_graph, agents, footprint=lambda computation: 1, capacity=lambda agent: 1, route=lambda source, target: 0 if source == target else 1, msg_load=lambda source, target: 0, hosting_cost=_hosting_cost(agents))` in `mapping`.

Checks that `mapping` equals `{'a1': ['c1'], 'a2': ['c2']}`.

### [`test_ilp_cgdp_rejects_fixed_assignments_over_capacity`](test_distribution_oilp_cgdp.py#L101)

Creates `computation_graph` with `ComputationGraph(nodes=[ComputationNode('c1')])` and sets `agents` to `[AgentDef('a1', capacity=1, default_hosting_cost=1, hosting_costs={'c1': 0}), AgentDef('a2', capacity=10, default_hosting_cost=1)]`.

Checks that `oilp_cgdp.ilp_cgdp(computation_graph, agents, footprint=lambda computation: 2, capacity=lambda agent: 1 if agent == 'a1' else 10, route=lambda source, target: 0 if source == target else 1, msg_load=lambda source, target: 0, hosting_cost=_hosting_cost(agents))` raises `ImpossibleDistributionException` with a message matching `'Not enough capacity'`.

### [`test_distribute_handles_mixed_fixed_and_free_computations`](test_distribution_oilp_cgdp.py#L120)

- Creates `computation_graph` with `ComputationGraph(nodes=[ComputationNode('c1', neighbors=['c2']), ComputationNode('c2', neighbors=['c1'])])`.
- Captures `oilp_cgdp.distribute(computation_graph, agents, memory_footprint_estimate=lambda computation: 1, communication_load=lambda computation, other: 1)` in `distribution`.

Checks that `distribution.agent_for('c1')` equals `'a1'` and `distribution.agent_for('c2')` equals `'a1'`.
