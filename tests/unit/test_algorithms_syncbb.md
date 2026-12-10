# SyncBB computations

Covers ordered branch-and-bound search, pruning, best assignments, and termination in minimization and maximization. [test_algorithms_syncbb.py](test_algorithms_syncbb.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_syncbb.py`.

## Tests

### [`test_build_computation_returns_syncbb_instance`](test_algorithms_syncbb.py#L133)

- Captures `toy_pb_computation_graph.computation('vA')` in `comp_node`.
- Captures `AlgorithmDef.build_with_default_param('syncbb')` in `algo_def`.
- Creates `comp_def` with `ComputationDef(comp_node, algo_def)`.
- Captures `syncbb.build_computation(comp_def)` in `comp`.

Checks that `comp` is an instance of `SyncBBComputation` and the name of `comp` equals `'vA'`.

### [`test_syncbb_has_no_objective_algorithm_parameter`](test_algorithms_syncbb.py#L144)

Checks that `syncbb.algo_params` equals an empty list.

### [`test_syncbb_rejects_invalid_mode`](test_algorithms_syncbb.py#L148)

Captures `toy_pb_computation_graph.computation('vA')` in `comp_node`, creates `algo_def` with `AlgorithmDef('syncbb', {}, 'optimize')`, and creates `comp_def` with `ComputationDef(comp_node, algo_def)`.

Checks that `SyncBBComputation(comp_def)` raises `ComputationException` with a message matching `'requires mode'`.

### [`test_memory_footprint_estimate_counts_path_token`](test_algorithms_syncbb.py#L157)

Captures `toy_pb_computation_graph.computation('vB')` in `comp_node`.

Checks that `syncbb.memory_footprint_estimate(comp_node)` equals `syncbb.LOCAL_STATE_SIZE + syncbb.BOUND_SIZE + 4 * syncbb.PATH_ELEMENT_SIZE`.

### [`test_communication_load_only_uses_order_links`](test_algorithms_syncbb.py#L167)

Captures `toy_pb_computation_graph.computation('vA')` in `comp_node`.

Checks that `syncbb.communication_load(comp_node, 'vB')` equals `syncbb.HEADER_SIZE + syncbb.BOUND_SIZE + 3 * syncbb.PATH_ELEMENT_SIZE` and `syncbb.communication_load(comp_node, 'vC')` equals `0`.

### [`test_terminate_message_has_no_payload`](test_algorithms_syncbb.py#L176)

Creates `message` with `SyncBBTerminateMessage()`.

The test checks the following.

- The type of `message` equals `'terminate'`.
- The size of `message` equals `0`.
- `str(message)` equals `'terminate()'`.
- `repr(message)` equals `'terminate()'`.
- `message` equals `SyncBBTerminateMessage()`.

### [`test_get_candidates_no_value_selected`](test_algorithms_syncbb.py#L186)

Creates `d` with `Domain('d', 'vals', [0, 1, 2, 3])`, creates `v` with `Variable('v', d)`, and captures `get_value_candidates(v, None)` in `obtained`.

Checks that `obtained` equals `[0, 1, 2, 3]`.

### [`test_get_candidate_value_selected`](test_algorithms_syncbb.py#L194)

Creates `d` with `Domain('d', 'vals', ['vB', 'vD', 'vA', 'vE'])`, creates `v` with `Variable('v', d)`, and captures `get_value_candidates(v, 'vB')` in `obtained`.
Checks that `obtained` equals `['vD', 'vA', 'vE']`.

Captures `get_value_candidates(v, 'vA')` in `obtained`.
Checks that `obtained` equals `['vE']`.

Captures `get_value_candidates(v, 'vE')` in `obtained`.
Checks that `obtained` equals an empty list.

### [`test_get_next_assignement_empty_path_no_bound`](test_algorithms_syncbb.py#L208)

Captures `float('inf')` in `bound` and captures `get_next_assignment(variable, None, var_constraints, [], bound, 'min')` in `obtained`.

Checks that `obtained` equals `('R', 0)`.

### [`test_constraints_for_variable_uses_exact_variable_names`](test_algorithms_syncbb.py#L218)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v10` with `Variable('v10', [0, 1])`, and captures `constraint_from_str('c1', '0 if v1 == v10 else 1', [v1, v10])` in `c1`.

Checks that `constraints_for_variable([c1], 'v1')` equals `[c1]`, `constraints_for_variable([c1], 'v10')` equals `[c1]`, and `constraints_for_variable([c1], 'v')` equals an empty list.

### [`test_get_next_assignment_no_bound`](test_algorithms_syncbb.py#L228)

Captures `float('inf')` in `bound` and captures `get_next_assignment(v_b, None, constraints_b, [('vA', 'R', 0)], bound, 'min')` in `obtained`.
Checks that `obtained` equals `('R', 5)`.

Captures `get_next_assignment(v_c, None, constraints_c, [('vA', 'R', 0), ('vB', 'R', 5)], bound, 'min')` in `obtained`.
Checks that `obtained` equals `('R', 10)`.

Captures `get_next_assignment(v_d, None, constraints_d, [('vA', 'R', 0), ('vB', 'R', 5), ('vC', 'R', 10)], bound, 'min')` in `obtained`.
Checks that `obtained` equals `('R', 3)`.

### [`test_get_next_assignment_respects_min_bound`](test_algorithms_syncbb.py#L257)

Captures `get_next_assignment(v_b, None, constraints_b, [('vA', 'R', 0)], 5, 'min')` in `obtained`.

Checks that `obtained` is `None`.

### [`test_get_next_assignment_skips_current_value`](test_algorithms_syncbb.py#L268)

Captures `get_next_assignment(v_b, 'R', constraints_b, [('vA', 'R', 0)], float('inf'), 'min')` in `obtained`.

Checks that `obtained` equals `('G', 8)`.

### [`test_get_next_assignment_rejects_candidate_pruned_after_partial_path`](test_algorithms_syncbb.py#L279)

- Creates `v2` with `Variable('v2', [0, 1, 2])`.
- Captures `constraint_from_str('c0_2', '{(0, 0): 5, (0, 1): 9, (0, 2): 3, (1, 0): 8, (1, 1): 2, (1, 2): 4, (2, 0): 2, (2, 1): 1, (2, 2): 9}[(v0, v2)]', [v0, v2])` in `c0_2`.
- Captures `constraint_from_str('c1_2', '{(0, 0): 4, (0, 1): 8, (0, 2): 9, (1, 0): 2, (1, 1): 4, (1, 2): 1, (2, 0): 1, (2, 1): 5, (2, 2): 7}[(v1, v2)]', [v1, v2])` in `c1_2`.
- Captures `get_next_assignment(v2, 0, [c0_2, c1_2], [('v0', 0, 0), ('v1', 2, 0)], 10, 'min')` in `obtained`.

Checks that `obtained` is `None`.

### [`test_computations_message_at_start`](test_algorithms_syncbb.py#L310)

Captures `get_computation_instance(toy_pb_computation_graph, 'vA')` in `comp_a`.
Checks that `comp_a.previous_var` is `None` and `comp_a.next_var` equals `'vB'`.

Calls `comp_a.start()`.
Checks that at least one call to `comp_a._msg_sender` uses `'vA', 'vB', SyncBBForwardMessage([('vA', 'R', 0)], float('inf')), None, None`.

Captures `get_computation_instance(toy_pb_computation_graph, 'vC')` in `comp_c`.
Checks that `comp_c.previous_var` equals `'vB'` and `comp_c.next_var` equals `'vD'`.

Calls `comp_c.start()`.
Checks that `comp_c.message_sender` receives no calls.

### [`test_computation_start_uses_max_initial_bound`](test_algorithms_syncbb.py#L328)

Captures `get_computation_instance(toy_pb_computation_graph, 'vA', mode='max')` in `comp_a` and calls `comp_a.start()`.

Checks that at least one call to `comp_a._msg_sender` uses `'vA', 'vB', SyncBBForwardMessage([('vA', 'R', 0)], float('-inf')), None, None`.

### [`test_forward_message_extends_path`](test_algorithms_syncbb.py#L338)

Captures `get_computation_instance(toy_pb_computation_graph, 'vB')` in `comp_b` and calls `comp_b.on_forward_message('vA', SyncBBForwardMessage([('vA', 'R', 0)], float('inf')), 0)`.

Checks that `comp_b._msg_sender` is called exactly once with `'vB', 'vC', SyncBBForwardMessage([('vA', 'R', 0), ('vB', 'R', 5)], float('inf')), None, None` and `comp_b.cycle_count` equals `1`.

### [`test_forward_message_backtracks_when_no_value_with_bound`](test_algorithms_syncbb.py#L355)

Captures `get_computation_instance(toy_pb_computation_graph, 'vB')` in `comp_b`, sets `comp_b.upper_bound` to `5`, and calls `comp_b.on_forward_message('vA', SyncBBForwardMessage([('vA', 'R', 0)], 5), 0)`.

Checks that `comp_b._msg_sender` is called exactly once with `'vB', 'vA', SyncBBBackwardMessage([('vA', 'R', 0)], 5), None, None` and `comp_b.cycle_count` equals `1`.

### [`test_last_variable_updates_bound_and_backtracks`](test_algorithms_syncbb.py#L375)

Captures `get_computation_instance(toy_pb_computation_graph, 'vD')` in `comp_d`, sets `path` to `[('vA', 'R', 0), ('vB', 'R', 5), ('vC', 'R', 10)]`, and calls `comp_d.on_forward_message('vC', SyncBBForwardMessage(path, float('inf')), 0)`.

The test checks the following.

- `comp_d.upper_bound` equals `18`.
- The selected value of `comp_d` equals `'R'`.
- The current cost of `comp_d` equals `18`.
- `comp_d._msg_sender` is called exactly once with `'vD', 'vC', SyncBBBackwardMessage(path, 18), None, None`.
- `comp_d.cycle_count` equals `1`.

### [`test_backward_message_updates_bound_and_tries_next_value`](test_algorithms_syncbb.py#L390)

Captures `get_computation_instance(toy_pb_computation_graph, 'vB')` in `comp_b` and calls `comp_b.on_backward_msg('vC', SyncBBBackwardMessage([('vA', 'R', 0), ('vB', 'R', 5)], 12), 0)`.

The test checks the following.

- `comp_b.upper_bound` equals `12`.
- The selected value of `comp_b` equals `'R'`.
- The current cost of `comp_b` equals `12`.
- `comp_b._msg_sender` is called exactly once with `'vB', 'vC', SyncBBForwardMessage([('vA', 'R', 0), ('vB', 'G', 8)], 12), None, None`.
- `comp_b.cycle_count` equals `1`.

### [`test_backward_message_backtracks_when_domain_is_exhausted`](test_algorithms_syncbb.py#L412)

Captures `get_computation_instance(toy_pb_computation_graph, 'vB')` in `comp_b` and calls `comp_b.on_backward_msg('vC', SyncBBBackwardMessage([('vA', 'R', 0), ('vB', 'G', 8)], 12), 0)`.

Checks that `comp_b._msg_sender` is called exactly once with `'vB', 'vA', SyncBBBackwardMessage([('vA', 'R', 0)], 12), None, None` and `comp_b.cycle_count` equals `1`.

### [`test_first_variable_terminates_when_backtracking_exhausts_domain`](test_algorithms_syncbb.py#L427)

Captures `get_computation_instance(toy_pb_computation_graph, 'vA')` in `comp_a` and calls `comp_a.on_backward_msg('vB', SyncBBBackwardMessage([('vA', 'G', 0)], 12), 0)`.

Checks that `comp_a.finished` is called exactly once with no arguments, `comp_a._msg_sender` is called exactly once with `'vA', 'vB', SyncBBTerminateMessage(), None, None`, and `comp_a.cycle_count` equals `1`.

### [`test_terminate_message_is_forwarded_and_finishes`](test_algorithms_syncbb.py#L442)

Captures `get_computation_instance(toy_pb_computation_graph, 'vB')` in `comp_b` and calls `comp_b.on_terminate_message('vA', SyncBBTerminateMessage(), 0)`.

Checks that `comp_b.finished` is called exactly once with no arguments, `comp_b._msg_sender` is called exactly once with `'vB', 'vC', SyncBBTerminateMessage(), None, None`, and `comp_b.cycle_count` equals `1`.

### [`test_solve_min`](test_algorithms_syncbb.py#L455)

- Creates `dcop` with `DCOP(name='toy', variables={v.name: v for v in variables}, constraints={c.name: c for c in constraints}, objective='min')`.
- Calls `dcop.add_agents(create_agents('a', [1, 2, 3, 4]))`.
- Solves `dcop` with `'syncbb'` and `'oneagent'` distribution and records the result as `assignment`.

Checks that `assignment` equals `{'vA': 'G', 'vB': 'G', 'vC': 'G', 'vD': 'G'}`.

### [`test_solve_max`](test_algorithms_syncbb.py#L474)

- Creates `dcop` with `DCOP(name='toy', variables={v.name: v for v in variables}, constraints={c.name: c for c in constraints}, objective='max')`.
- Calls `dcop.add_agents(create_agents('a', [1, 2, 3, 4]))`.
- Solves `dcop` with `'syncbb'` and `'oneagent'` distribution and records the result as `assignment`.

Checks that `assignment` equals `{'vA': 'G', 'vB': 'R', 'vC': 'R', 'vD': 'G'}`.

### [`test_solve_max_does_not_prune_low_partial_utility`](test_algorithms_syncbb.py#L491)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Calls `dcop.add_agents(create_agents('a', [1, 2, 3]))`.
- Solves `dcop` with `'syncbb'` and `'oneagent'` distribution and records the result as `assignment`.
- Captures `sum((c(**{v.name: assignment[v.name] for v in c.dimensions}) for c in constraints))` in `cost`.

Checks that the `'v0'` entry in `assignment` equals `1`, the `'v2'` entry in `assignment` equals `0`, and `cost` equals `100`.

### [`test_solve_min_with_candidate_pruned_after_partial_path`](test_algorithms_syncbb.py#L528)

- Captures `constraint_from_str('c0_2', '{(0, 0): 5, (0, 1): 9, (0, 2): 3, (1, 0): 8, (1, 1): 2, (1, 2): 4, (2, 0): 2, (2, 1): 1, (2, 2): 9}[(v0, v2)]', [v0, v2])` in `c0_2`.
- Captures `constraint_from_str('c1_2', '{(0, 0): 4, (0, 1): 8, (0, 2): 9, (1, 0): 2, (1, 1): 4, (1, 2): 1, (2, 0): 1, (2, 1): 5, (2, 2): 7}[(v1, v2)]', [v1, v2])` in `c1_2`.
- Calls `dcop.add_agents(create_agents('a', [1, 2, 3]))`.
- Solves `dcop` with `'syncbb'` and `'oneagent'` distribution and records the result as `assignment`.

Checks that `assignment` equals `{'v0': 0, 'v1': 2, 'v2': 0}`.
