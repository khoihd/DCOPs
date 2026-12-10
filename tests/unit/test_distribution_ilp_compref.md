# Computation-preference ILP distribution

Checks the integer-programming model for computation placement, including capacities, costs, and constraints. [test_distribution_ilp_compref.py](test_distribution_ilp_compref.py)

Run with `uv run python -m pytest tests/unit/test_distribution_ilp_compref.py`.

## `TestLpModelHostingCost`

In the shared setup, `self.cg` comes from `ComputationGraph(graph_type='test', nodes=[c1, c2])` and `self.agents` comes from `[AgentDef('a1'), AgentDef('a2')]`.

### [`test_one_comp_on_each`](test_distribution_ilp_compref.py#L54)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=lambda a1, a2: 10, msg_load=lambda c1, c2: 10, hosting_cost=lambda a, c: 1)` in `mapping`.

Checks that the length of `mapping['a1']` equals `1` and the length of `mapping['a2']` equals `1`.

### [`test_one_comp_on_each_with_hosting_cost`](test_distribution_ilp_compref.py#L69)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=lambda a1, a2: 10, msg_load=lambda c1, c2: 10, hosting_cost=hosting_cost)` in `mapping`.

Checks that `mapping['a1']` contains `'c2'` and `mapping['a2']` contains `'c1'`.

### [`test_one_comp_on_each_with_pref_competition`](test_distribution_ilp_compref.py#L88)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=lambda a1, a2: 10, msg_load=lambda c1, c2: 10, hosting_cost=hosting_cost)` in `mapping`.

Checks that `mapping['a1']` contains `'c2'` and `mapping['a2']` contains `'c1'`.

### [`test_one_comp_on_each_with_pref_competition2`](test_distribution_ilp_compref.py#L107)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 20, route=lambda a1, a2: 10, msg_load=lambda c1, c2: 10, hosting_cost=hosting_cost)` in `mapping`.

Checks that `mapping['a2']` contains `'c2'` and `mapping['a2']` contains `'c1'`.

## `TestLpModelMsgLoad`

In the shared setup, `self.cg` comes from `ComputationGraph(graph_type='test', nodes=[c1, c2])` and `self.agents` comes from `[AgentDef('a1'), AgentDef('a2'), AgentDef('a3')]`.

### [`test_one_costly_route`](test_distribution_ilp_compref.py#L138)

- Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=route, msg_load=lambda c1, c2: 1, hosting_cost=lambda c, a: 0)` in `mapping`.
- Sets `invalid_dist` from `len(mapping['a1']) == 1 and len(mapping['a2']) == 1`.

Checks that `invalid_dist` evaluates to false.

### [`test_two_costly_routes`](test_distribution_ilp_compref.py#L157)

- Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=route, msg_load=lambda c1, c2: 1, hosting_cost=lambda c, a: 1)` in `mapping`.
- Sets `valid_dist` from `'c1' in mapping['a2'] and 'c2' in mapping['a3'] or ('c1' in mapping['a3'] and 'c2' in mapping['a2'])`.

Checks that `valid_dist` evaluates to true.

## `TestLpModelRouteAndPref`

In the shared setup, `self.cg` comes from `ComputationGraph(graph_type='test', nodes=[c1, c2])` and `self.agents` comes from `[AgentDef('a1'), AgentDef('a2'), AgentDef('a3')]`.

### [`test_one_costly_route`](test_distribution_ilp_compref.py#L191)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=route, msg_load=lambda c1, c2: 10, hosting_cost=hosting_cost)` in `mapping`.

Checks that `mapping['a2']` contains `'c1'` and `mapping['a3']` contains `'c2'`.

## `TestLpModelWithHyperGraph`

In the shared setup, `self.cg` comes from `ComputationConstraintsHyperGraph(nodes)` and `self.agents` comes from `[AgentDef('a1'), AgentDef('a2'), AgentDef('a3')]`.

### [`test_sharing_computation`](test_distribution_ilp_compref.py#L235)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 10, route=lambda a1, a2: 1, msg_load=lambda c1, c2: 10, hosting_cost=lambda c, a: 0)` in `mapping`.

Checks that the length of `mapping['a1']` equals `1`, the length of `mapping['a2']` equals `1`, and the length of `mapping['a3']` equals `1`.

### [`test_group_computations`](test_distribution_ilp_compref.py#L249)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 100, route=lambda a1, a2: 1, msg_load=lambda c1, c2: 10, hosting_cost=lambda c, a: 0)` in `mapping`.

Checks that the length of `mapping['a1']` equals `3` or the length of `mapping['a2']` equals `3` or the length of `mapping['a3']` equals `3`.

### [`test_split_in_two_groups`](test_distribution_ilp_compref.py#L263)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 20, route=route, msg_load=lambda c1, c2: 10, hosting_cost=lambda c, a: 0)` in `mapping`.

Checks that the length of `mapping['a1']` equals `0` or the length of `mapping['a2']` equals `0`.

### [`test_split_in_two_groups_prefa1`](test_distribution_ilp_compref.py#L280)

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 20, route=route, msg_load=lambda c1, c2: 10, hosting_cost=hosting_costa1)` in `mapping`.
Checks that the length of `mapping['a2']` equals `0`.

Captures `lp_model(self.cg, self.agents, footprint=lambda c: 10, capacity=lambda a: 20, route=route, msg_load=lambda c1, c2: 10, hosting_cost=lambda a, _: 0 if a == 'a2' else 10)` in `mapping`.
Checks that the length of `mapping['a1']` equals `0`.
