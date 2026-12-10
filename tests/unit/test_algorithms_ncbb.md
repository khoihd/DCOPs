# NCBB computations

Covers pseudotree messages, bounds and pruning, assignment selection, and how the search terminates. [test_algorithms_ncbb.py](test_algorithms_ncbb.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_ncbb.py`.

## Tests

### [`test_build_computation_returns_ncbb_instance`](test_algorithms_ncbb.py#L163)

- Captures `single_variable_pb.computation('x1')` in `comp_node`.
- Captures `AlgorithmDef.build_with_default_param('ncbb')` in `algo_def`.
- Creates `comp_def` with `ComputationDef(comp_node, algo_def)`.
- Captures `ncbb.build_computation(comp_def)` in `comp`.

Checks that `comp` is an instance of `NcbbAlgo` and the name of `comp` equals `'x1'`.

### [`test_ncbb_has_no_objective_algorithm_parameter`](test_algorithms_ncbb.py#L174)

Checks that `ncbb.algo_params` equals an empty list.

### [`test_create_computation_no_links`](test_algorithms_ncbb.py#L178)

Captures `get_computation_instance(single_variable_pb, 'x1')` in `comp`.

The test checks the following.

- The optimization direction of `comp` equals `'min'`.
- `comp` is a leaf.
- `comp` is the root.
- The name of `comp` equals `'x1'`.

### [`test_create_computation_one_neighbor`](test_algorithms_ncbb.py#L187)

Captures `get_computation_instance(two_variables_pb, 'x1')` in `comp`.

Checks that the optimization direction of `comp` equals `'min'`, `comp` is a leaf or `comp` is the root, and the name of `comp` equals `'x1'`.

### [`test_create_computation_three_variables`](test_algorithms_ncbb.py#L196)

Captures `get_computation_instance(three_variables_pb, 'x1')` in `comp`.
The test checks the following.

- The optimization direction of `comp` equals `'min'`.
- `comp` is not a leaf.
- `comp` is the root.
- The name of `comp` equals `'x1'`.
- `set(comp._children)` equals `{'x2', 'x3'}`.

Captures `get_computation_instance(three_variables_pb, 'x2')` in `comp`.
The test checks the following.

- The optimization direction of `comp` equals `'min'`.
- `comp` is a leaf.
- `comp` is not the root.
- The name of `comp` equals `'x2'`.
- The pseudotree child list of `comp` is empty.
- The pseudotree parent of `comp` equals `'x1'`.
- The pseudotree ancestor list of `comp` equals `['x1']`.

### [`test_problem_with_non_binary_constraints_raises_exception`](test_algorithms_ncbb.py#L218)

Creates `v1` with `Variable('v1', d)`, creates `v2` with `Variable('v2', d)`, creates `v3` with `Variable('v3', d)`, and captures `build_computation_graph(None, constraints=[c1], variables=[v1, v2, v3])` in `g`.

The test checks the following.

- `get_computation_instance(g, 'v1')` raises `ComputationException`.
- `str(comp_exc.value)` contains `f' with arity {3}'`.
- `get_computation_instance(g, 'v3')` raises `ComputationException`.
- `str(comp_exc.value)` contains `f' with arity {3}'`.
- `get_computation_instance(g, 'v2')` raises `ComputationException`.
- `str(comp_exc.value)` contains `f' with arity {3}'`.

### [`test_create_computations`](test_algorithms_ncbb.py#L238)

Captures `get_computation_instance(toy_pb, 'A')` in `comp_a`.
The test checks the following.

- `comp_a` is the root.
- The pseudotree ancestor list of `comp_a` equals an empty list.
- `comp_a._ancestor_constraints` equals an empty list.
- `set(comp_a._descendants)` equals `{'D', 'B', 'C'}`.
- `comp_a._descendants_by_child` equals `{'B': ['B', 'D'], 'C': ['C']}`.

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d`.
The test checks the following.

- `comp_d` is not the root.
- The pseudotree parent of `comp_d` equals `'B'`.
- `set(comp_d._ancestors)` equals `{'A', 'B'}`.
- `{c.name for c in comp_d._ancestor_constraints}` equals `{'c3', 'c4'}`.

### [`test_select_value_at_root_simple_variable`](test_algorithms_ncbb.py#L254)

Captures `get_computation_instance(three_variables_pb, 'x1')` in `comp`.
Checks that the selected value of `comp` is `None`.

Calls `comp.start()`.
Checks that `['R', 'B']` contains the selected value of `comp` and the call count of `comp._msg_sender` equals `2`.

Creates `msg` with `ValueMessage(comp.current_value)`.
Checks that at least one call to `comp._msg_sender` uses `'x1', 'x2', msg, None, None` and at least one call to `comp._msg_sender` uses `'x1', 'x3', msg, None, None`.

### [`test_select_value_at_root`](test_algorithms_ncbb.py#L270)

Captures `get_computation_instance(toy_pb, 'A')` in `comp`.
Checks that the selected value of `comp` is `None`.

Calls `comp.start()`.
Checks that `['R', 'B']` contains the selected value of `comp` and the call count of `comp._msg_sender` equals `3`.

Creates `msg` with `ValueMessage(comp.current_value)`.
Checks that at least one call to `comp._msg_sender` uses `'A', 'B', msg, None, None`, at least one call to `comp._msg_sender` uses `'A', 'C', msg, None, None`, and at least one call to `comp._msg_sender` uses `'A', 'D', msg, None, None`.

### [`test_no_value_selection_at_start_when_not_root`](test_algorithms_ncbb.py#L287)

Captures `get_computation_instance(three_variables_pb, 'x2')` in `comp`.
Checks that `comp` is not the root and the selected value of `comp` is `None`.

Calls `comp.start()`.
Checks that the selected value of `comp` is `None` and `comp.message_sender` receives no calls.

### [`test_select_value_in_dfs_only_one_ancestor`](test_algorithms_ncbb.py#L301)

Captures `get_computation_instance(toy_pb, 'B')` in `comp`, calls `comp.start()`, and calls `comp.value_phase('A', 'R')`.
Checks that the selected value of `comp` equals `'B'` and `comp._upper_bound` equals `0`.

Creates `msg` with `ValueMessage('B')`.
Checks that at least one call to `comp._msg_sender` uses `'B', 'D', msg, None, None`.

### [`test_select_value_in_dfs_two_ancestors`](test_algorithms_ncbb.py#L314)

Captures `get_computation_instance(toy_pb, 'D')` in `comp`, calls `comp.start()`, calls `comp.value_phase('A', 'R')`, and calls `comp.value_phase('B', 'B')`.

Checks that the selected value of `comp` equals `'B'`.

### [`test_value_phase_waits_for_all_ancestors`](test_algorithms_ncbb.py#L330)

Captures `get_computation_instance(toy_pb, 'D')` in `comp` and calls `comp.value_phase('A', 'R')`.

Checks that the selected value of `comp` is `None`, `comp._upper_bound` is `None`, and `comp.message_sender` receives no calls.

### [`test_value_phase_rejects_non_ancestor_sender`](test_algorithms_ncbb.py#L340)

Captures `get_computation_instance(toy_pb, 'B')` in `comp`.

Checks that `comp.value_phase('C', 'R')` raises `ComputationException` and `str(comp_exc.value)` contains `'which is not an ancestor'`.

### [`test_value_phase_supports_max_mode_as_negated_minimization`](test_algorithms_ncbb.py#L349)

Captures `get_computation_instance(toy_pb, 'B', mode='max')` in `comp` and calls `comp.value_phase('A', 'R')`.

Checks that the selected value of `comp` equals `'R'`, `comp.agent_cost({'A': 'R', 'B': 'R'})` equals `-5`, and `comp._upper_bound` equals `0`.

### [`test_communication_load`](test_algorithms_ncbb.py#L359)

Captures `two_variables_pb.computation('x1')` in `comp_node`.

Checks that `ncbb.communication_load(comp_node, 'x2')` equals `ncbb.HEADER_SIZE + ncbb.UNIT_SIZE`.

### [`test_memory_footprint_estimate`](test_algorithms_ncbb.py#L365)

Captures `two_variables_pb.computation('x1')` in `comp_node`.

Checks that `ncbb.memory_footprint_estimate(comp_node)` equals `2 * ncbb.UNIT_SIZE`.

### [`test_cost_msg_from_leaf`](test_algorithms_ncbb.py#L371)

Captures `get_computation_instance(toy_pb, 'C')` in `comp_c`, calls `comp_c.start()`, and calls `comp_c.value_phase('A', 'R')`.
Checks that the selected value of `comp_c` equals `'B'`.

Creates `msg` with `CostMessage(0)`.
Checks that at least one call to `comp_c._msg_sender` uses `'C', 'A', msg, None, None`.

### [`test_cost_msg_from_subtree_d`](test_algorithms_ncbb.py#L383)

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d`, calls `comp_d.start()`, sets `comp_d._upper_bound` to `2`, and calls `comp_d.cost_phase('E', 0)`.
Checks that `comp_d._upper_bound` equals `2`.

Creates `msg` with `CostMessage(2)`.
Checks that at least one call to `comp_d._msg_sender` uses `'D', 'B', msg, None, None`.

### [`test_cost_msg_from_subtree_b`](test_algorithms_ncbb.py#L396)

Captures `get_computation_instance(toy_pb, 'B')` in `comp_b`, calls `comp_b.start()`, sets `comp_b._upper_bound` to `1`, and calls `comp_b.cost_phase('D', 2)`.
Checks that `comp_b._upper_bound` equals `3`.

Creates `msg` with `CostMessage(3)`.
Checks that at least one call to `comp_b._msg_sender` uses `'B', 'A', msg, None, None`.

### [`test_cost_msg_at_root`](test_algorithms_ncbb.py#L408)

Captures `get_computation_instance(toy_pb, 'A')` in `comp_a`, calls `comp_a.start()`, calls `comp_a.cost_phase('B', 3)`, and calls `comp_a.cost_phase('C', 0)`.

Checks that `comp_a._upper_bound` equals `3`.

### [`test_cost_phase_rejects_non_child_sender`](test_algorithms_ncbb.py#L419)

Captures `get_computation_instance(toy_pb, 'B')` in `comp` and sets `comp._upper_bound` to `0`.

Checks that `comp.cost_phase('C', 1)` raises `ComputationException` and `str(comp_exc.value)` contains `'which is not a children'`.

### [`test_root_enters_search_after_all_children_report_costs`](test_algorithms_ncbb.py#L429)

Captures `get_computation_instance(toy_pb, 'A')` in `comp_a`, sets `comp_a._upper_bound` to `0`, and calls `comp_a.cost_phase('B', 3)`.
Checks that `comp_a.phase` equals `'INIT'` and `comp_a.search` receives no calls.

Calls `comp_a.cost_phase('C', 2)`.
Checks that `comp_a._upper_bound` equals `5`, `comp_a.phase` equals `'SEARCH'`, and `comp_a.search` is called exactly once with no arguments.

### [`test_on_new_cycle_dispatches_value_messages`](test_algorithms_ncbb.py#L446)

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d` and calls `comp_d.on_new_cycle({'A': (ValueMessage('R'), 0), 'B': (ValueMessage('B'), 0)}, 1)`.

Checks that at least one call to `comp_d.value_phase` uses `'A', 'R'` and at least one call to `comp_d.value_phase` uses `'B', 'B'`.

### [`test_on_new_cycle_dispatches_cost_message`](test_algorithms_ncbb.py#L458)

Captures `get_computation_instance(toy_pb, 'B')` in `comp_b` and calls `comp_b.on_new_cycle({'D': (CostMessage(2), 0)}, 1)`.

Checks that `comp_b.cost_phase` is called exactly once with `'D', 2`.

### [`test_on_new_cycle_dispatches_mixed_init_messages`](test_algorithms_ncbb.py#L467)

Captures `get_computation_instance(toy_pb, 'B')` in `comp_b` and calls `comp_b.on_new_cycle({'A': (ValueMessage('R'), 0), 'D': (CostMessage(2), 0)}, 1)`.

Checks that the selected value of `comp_b` equals `'B'` and `comp_b._upper_bound` equals `2`.

### [`test_on_new_cycle_rejects_init_messages_during_search`](test_algorithms_ncbb.py#L478)

Captures `get_computation_instance(toy_pb, 'B')` in `comp_b` and sets `comp_b.phase` to `'SEARCH'`.

Checks that `comp_b.on_new_cycle({'D': (CostMessage(2), 0)}, 1)` raises `ComputationException` and `str(comp_exc.value)` contains `'cost messages received'`.

### [`test_on_new_cycle_rejects_search_messages_during_init`](test_algorithms_ncbb.py#L488)

Captures `get_computation_instance(toy_pb, 'B')` in `comp_b`.

Checks that `comp_b.on_new_cycle({'A': (SearchMessage(5), 0)}, 1)` raises `ComputationException` and `str(comp_exc.value)` contains `'search messages received'`.

### [`test_agent_cost_matches_paper_definition`](test_algorithms_ncbb.py#L497)

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d`.

Checks that `comp_d.agent_cost({'A': 'R', 'B': 'B', 'D': 'B'})` equals `4`.

### [`test_lower_bound_matches_paper_definition`](test_algorithms_ncbb.py#L503)

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d`.

Checks that `comp_d.lower_bound({}, 0)` equals `1`, `comp_d.lower_bound({'A': 'R'}, 1)` equals `2`, and `comp_d.lower_bound({'A': 'R', 'B': 'B'}, 2)` equals `4`.

### [`test_lower_bound_supports_max_mode_as_negated_minimization`](test_algorithms_ncbb.py#L511)

Captures `get_computation_instance(toy_pb, 'D', mode='max')` in `comp_d`.

Checks that `comp_d.lower_bound({}, 0)` equals `-14`, `comp_d.lower_bound({'A': 'R'}, 1)` equals `-14`, and `comp_d.lower_bound({'A': 'R', 'B': 'B'}, 2)` equals `-5`.

### [`test_lower_bound_rejects_missing_fixed_ancestor`](test_algorithms_ncbb.py#L519)

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d`.

Checks that `comp_d.lower_bound({}, 1)` raises `ValueError` with a message matching `'Missing ancestor values'`.

### [`test_search_value_sends_lower_bound_delta`](test_algorithms_ncbb.py#L526)

Captures `get_computation_instance(toy_pb, 'D')` in `comp_d`, sets `comp_d.phase` to `'SEARCH'`, and calls `comp_d.search_value_phase('A', 'R')`.

Checks that `comp_d._search_context` equals `{'A': 'R'}` and `comp_d._msg_sender` is called exactly once with `'D', 'A', SearchCostMessage(1), None, None`.

### [`test_leaf_search_returns_best_shifted_cost`](test_algorithms_ncbb.py#L538)

Captures `get_computation_instance(toy_pb, 'C')` in `comp_c`, sets `comp_c.phase` to `'SEARCH'`, sets `comp_c._search_context` to `{'A': 'R'}`, and calls `comp_c.search_phase('A', 10)`.

Checks that the selected value of `comp_c` equals `'B'` and `comp_c._msg_sender` is called exactly once with `'C', 'A', SearchCostMessage(0), None, None`.

### [`test_root_search_announces_value_to_child_branch_descendants`](test_algorithms_ncbb.py#L551)

Captures `get_computation_instance(toy_pb, 'A')` in `comp_a`, sets `comp_a.phase` to `'SEARCH'`, sets `comp_a._upper_bound` to `10`, and calls `comp_a.search()`.

Checks that `sent_args` contains `('A', 'B', SearchValueMessage('R'), None, None)` and `sent_args` contains `('A', 'D', SearchValueMessage('R'), None, None)`.

### [`test_solve_min_finds_optimal_assignment`](test_algorithms_ncbb.py#L567)

- Sets `constraints` to `{}`.
- Creates `dcop` with `DCOP(name='three_variables', variables=variables, constraints=constraints, objective='min')`.
- Calls `dcop.add_agents(create_agents('a', [1, 2, 3]))`.
- Solves `dcop` with `'ncbb'` and `'oneagent'` distribution using `timeout=2` and records the result as `assignment`.

Checks that `assignment_cost(assignment, constraints.values())` equals `0`.

### [`test_solve_max_finds_optimal_assignment`](test_algorithms_ncbb.py#L586)

- Sets `constraints` to `{}`.
- Creates `dcop` with `DCOP(name='three_variables', variables=variables, constraints=constraints, objective='max')`.
- Calls `dcop.add_agents(create_agents('a', [1, 2, 3]))`.
- Solves `dcop` with `'ncbb'` and `'oneagent'` distribution using `timeout=2` and records the result as `assignment`.

Checks that `assignment_cost(assignment, constraints.values())` equals `2`.
