# DBA computations

Covers messages, weighted violations, local improvement, break and improve modes, and stopping. [test_algorithms_dba.py](test_algorithms_dba.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_dba.py`.

## Tests

### [`test_communication_load`](test_algorithms_dba.py#L67)

Creates `v` with `Variable('v1', [0, 1])`, creates `var_node` with `VariableComputationNode(v, [])`, and sets `expected` from `dba.UNIT_SIZE * 2 + dba.HEADER_SIZE`.

Checks that `dba.communication_load(var_node, 'f1')` equals `expected` and `dba.communication_load(var_node, 'another_neighbor')` equals `expected`.

### [`test_memory_footprint_estimate_one_constraint`](test_algorithms_dba.py#L76)

Creates `v2` with `Variable('v2', [0, 1])`, creates `v3` with `Variable('v3', [0, 1])`, captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`, and creates `v1_node` with `VariableComputationNode(v1, [c1])`.

Checks that `set(v1_node.neighbors)` equals `{'v2', 'v3'}` and `dba.memory_footprint_estimate(v1_node)` equals `dba.UNIT_SIZE * 2`.

### [`test_memory_footprint_estimate_two_constraints`](test_algorithms_dba.py#L88)

Creates `v2` with `Variable('v2', [0, 1])`, creates `v3` with `Variable('v3', [0, 1])`, creates `v4` with `Variable('v4', [0, 1])`, and creates `v1_node` with `VariableComputationNode(v1, [c1, c2, c3])`.

Checks that `set(v1_node.neighbors)` equals `{'v2', 'v3', 'v4'}` and `dba.memory_footprint_estimate(v1_node)` equals `dba.UNIT_SIZE * 3`.

### [`test_memory_footprint_estimate_counts_duplicate_neighbor_once`](test_algorithms_dba.py#L103)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Captures `constraint_from_str('c1', ' v1 == v2', [v1, v2])` in `c1`.
- Captures `constraint_from_str('c2', ' v1 != v2', [v1, v2])` in `c2`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1, c2])`.

Checks that `set(v1_node.neighbors)` equals `{'v2'}` and `dba.memory_footprint_estimate(v1_node)` equals `dba.UNIT_SIZE`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_dba.py#L114)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v10` with `Variable('v10', [0, 1])`, captures `constraint_from_str('c1', ' v1 == v10', [v1, v10])` in `c1`, and creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `set(v10_node.neighbors)` equals `{'v1'}` and `dba.memory_footprint_estimate(v10_node)` equals `dba.UNIT_SIZE`.

### [`test_footprint_on_computation_object`](test_algorithms_dba.py#L124)

Creates `v2` with `Variable('v2', [0, 1])`, captures `constraint_from_str('c1', ' v1 == v2', [v1, v2])` in `c1`, captures `_dba_computation(v1, [c1])` in `computation`, and replaces `dba.UNIT_SIZE` with `1`.

Checks that `computation.footprint()` equals `1`.

### [`test_build_computation_default_params`](test_algorithms_dba.py#L135)

Creates `v1` with `Variable('v1', [0, 1])`, captures `_computation_def(v1)` in `comp_def`, and captures `dba.build_computation(comp_def)` in `computation`.

The test checks the following.

- `computation` is an instance of `DbaComputation`.
- `computation.variable` equals `v1`.
- `computation.constraints` equals an empty list.
- `computation.neighbors` equals an empty set.
- `computation._max_distance` equals `50`.
- The optimization direction of `computation` equals `'starting'`.

### [`test_build_computation_with_params`](test_algorithms_dba.py#L149)

Creates `v1` with `Variable('v1', [0, 1])` and captures `_dba_computation(v1, params={'infinity': 42, 'max_distance': 3})` in `computation`.
Checks that `dba.INFINITY` equals `10000`, `computation._infinity` equals `42`, and `computation._max_distance` equals `3`.

Sets `computation._termination_counter` to `2`.
Checks that `computation.stop_condition()` evaluates to false.

Sets `computation._termination_counter` to `3`.
Checks that `computation.stop_condition()` evaluates to true.

### [`test_infinity_threshold_is_per_computation`](test_algorithms_dba.py#L165)

- Creates `v1` with `Variable('v1', [0])`.
- Creates `c1` with `UnaryFunctionRelation('c1', v1, lambda x: 50)`.
- Captures `_dba_computation(v1, [c1], params={'infinity': 40})` in `low_threshold`.
- Captures `_dba_computation(v1, [c1], params={'infinity': 60})` in `high_threshold`.

Checks that `low_threshold.compute_eval_value(0, [c1])` equals `(1, [(0, (0,))])` and `high_threshold.compute_eval_value(0, [c1])` equals `(0, [])`.

### [`test_build_computation_rejects_max_mode`](test_algorithms_dba.py#L179)

Creates `v1` with `Variable('v1', [0, 1])` and captures `_computation_def(v1, mode='max')` in `comp_def`.

Checks that `dba.build_computation(comp_def)` raises `ValueError` with a message matching `'only support minimization'`.

### [`test_unary_constraints_have_no_neighbors`](test_algorithms_dba.py#L187)

- Creates `v1` with `Variable('v1', [0, 1, 2])`.
- Creates `c1` with `UnaryFunctionRelation('c1', v1, lambda x: abs(x - 1))`.
- Creates `c2` with `UnaryFunctionRelation('c2', v1, lambda x: abs(x - 2))`.
- Captures `_dba_computation(v1, [c1, c2])` in `computation`.

Checks that `computation.neighbors` equals an empty set and `computation.constraints` equals `[c1, c2]`.

### [`test_start_without_neighbors_selects_local_value_and_stops`](test_algorithms_dba.py#L198)

Creates `v1` with `Variable('v1', [1])`, captures `_dba_computation(v1, [])` in `computation`, and calls `computation.on_start()`.

The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- The optimization direction of `computation` equals `'finished'`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.

### [`test_start_with_unary_constraints_selects_satisfying_value_and_stops`](test_algorithms_dba.py#L213)

Creates `v1` with `Variable('v1', [0, 1, 2])`, creates `c1` with `UnaryFunctionRelation('c1', v1, lambda x: 0 if x == 1 else dba.INFINITY)`, captures `_dba_computation(v1, [c1])` in `computation`, and calls `computation.on_start()`.

The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- The optimization direction of `computation` equals `'finished'`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.

### [`test_one_binary_constraint_has_one_neighbor`](test_algorithms_dba.py#L231)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v2` with `Variable('v2', [0, 1])`, captures `constraint_from_str('c1', ' v1 == v2', [v1, v2])` in `c1`, and captures `_dba_computation(v1, [c1])` in `computation`.

Checks that `computation.neighbors` equals `{'v2'}` and `computation.constraints` equals `[c1]`.

### [`test_dba_ok_message_properties`](test_algorithms_dba.py#L242)

Creates `message` with `DbaOkMessage('red')`.

The test checks the following.

- The type of `message` equals `'dba_ok'`.
- `message.value` equals `'red'`.
- The size of `message` equals `1`.
- `str(message)` equals `'DbaOkMessage(red)'`.
- `repr(message)` equals `'DbaOkMessage(red)'`.
- `message` equals `DbaOkMessage('red')`.
- `message` differs from `DbaOkMessage('blue')`.
- `message` differs from `object()`.

### [`test_dba_improve_message_properties`](test_algorithms_dba.py#L255)

Creates `message` with `DbaImproveMessage(3, 5, 2)`.

The test checks the following.

- The type of `message` equals `'dba_improve'`.
- `message.improve` equals `3`.
- `message.current_eval` equals `5`.
- `message.termination_counter` equals `2`.
- The size of `message` equals `1`.
- `str(message)` equals `'DbaImproveMessage(improve:3, eval: 5)'`.
- `repr(message)` equals `'DbaImproveMessage(3, 5)'`.
- `message` equals `DbaImproveMessage(3, 5, 2)`.
- `message` differs from `DbaImproveMessage(4, 5, 2)`.
- `message` differs from `DbaImproveMessage(3, 4, 2)`.
- `message` differs from `object()`.

### [`test_dba_end_message_properties`](test_algorithms_dba.py#L271)

Creates `message` with `DbaEndMessage()`.

The test checks the following.

- The type of `message` equals `'dba_end'`.
- The size of `message` equals `1`.
- `str(message)` equals `'DbaEndMessage()'`.
- `repr(message)` equals `'DbaEndMessage()'`.
- `message` equals `DbaEndMessage()`.
- `message` differs from `object()`.

### [`test_compute_eval_value_counts_violated_constraints_and_weights`](test_algorithms_dba.py#L282)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `c1` with `UnaryFunctionRelation('c1', v1, lambda x: 0 if x == 1 else dba.INFINITY)`.
- Creates `c2` with `UnaryFunctionRelation('c2', v1, lambda x: dba.INFINITY if x == 1 else 0)`.
- Captures `_dba_computation(v1, [c1, c2])` in `computation`.

Checks that `computation.compute_eval_value(1, [c1, c2])` equals `(1, [(1, (1,))])`, `computation.compute_eval_value(0, [c1, c2])` equals `(1, [(0, (0,))])`, and `computation.compute_eval_value(1, [c1, c2], collect_violated=False)` equals `(1, None)`.

Calls `computation._increase_weights([(1, (1,))])`.
Checks that `computation.compute_eval_value(1, [c1, c2])` equals `(2, [(1, (1,))])`.

### [`test_compute_eval_value_uses_exact_violation_tuple_weights`](test_algorithms_dba.py#L302)

Captures `_dba_computation(v1, [c1])` in `computation`, sets `red_context` to `{'v2': 'R'}`, slices `c1` using `red_context` and saves the result as `red_relation`, and sets `red_violation` to `(0, ('R', 'R'))`.
Checks that `computation.compute_eval_value('R', [red_relation], context=red_context)` equals `(1, [red_violation])`.

Calls `computation._increase_weights([red_violation])`.
Checks that `computation.compute_eval_value('R', [red_relation], context=red_context)` equals `(2, [red_violation])`.

Sets `green_context` to `{'v2': 'G'}` and slices `c1` using `green_context` and saves the result as `green_relation`.
Checks that `computation.compute_eval_value('G', [green_relation], context=green_context)` equals `(1, [(0, ('G', 'G'))])`.

### [`test_compute_best_improvement_returns_all_best_values`](test_algorithms_dba.py#L332)

- Creates `v1` with `Variable('v1', [0, 1, 2])`.
- Creates `c1` with `UnaryFunctionRelation('c1', v1, lambda x: 0 if x in [1, 2] else dba.INFINITY)`.
- Captures `_dba_computation(v1, [c1])` in `computation`.
- Captures `computation._compute_best_improvement([c1])` in `(best_values, best_eval)`.

Checks that `best_values` equals `[1, 2]` and `best_eval` equals `0`.

### [`test_improve_keeps_direct_call_violated_constraint_fallback`](test_algorithms_dba.py#L345)

Captures `_dba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0)`, captures `computation.compute_eval_value(0, [c1])` in `(computation.__cost__, _)`, and calls `computation.improve([c1])`.

Checks that `computation._violated_constraints` equals `[(0, (0,))]`.

### [`test_select_and_send_random_value_when_starting`](test_algorithms_dba.py#L359)

Creates `v1` with `Variable('v1', [0, 1, 2])`, captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`, captures `_dba_computation(v1, [c1])` in `computation`, and calls `computation.start()`.
Checks that `v1.domain` contains the selected value of `computation` and `computation._in_wait_ok_mode()` evaluates to true.

Creates `expected_message` with `DbaOkMessage(computation.current_value)`.
Checks that `message_sender` receives `[call('v1', 'v2', expected_message, None, None), call('v1', 'v3', expected_message, None, None)]` in any order and the call count of `message_sender` equals `2`.

### [`test_ok_message_received_outside_ok_mode_is_postponed`](test_algorithms_dba.py#L383)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_dba_computation(v1, [c1])` in `computation`, sets `computation._mode` to `'improve'`, and calls `computation._on_ok_msg('v2', DbaOkMessage(1), None)`.

Checks that the neighbor-value mapping of `computation` equals an empty mapping and `computation.__postponed_ok_messages__` equals `[('v2', DbaOkMessage(1))]`.

### [`test_postponed_ok_message_is_processed_when_returning_to_ok_mode`](test_algorithms_dba.py#L400)

Captures `_dba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0)`, calls `computation.__postponed_ok_messages__.append(('v2', DbaOkMessage(1)))`, and calls `computation._go_to_wait_ok_mode()`.

The test checks the following.

- `computation._in_wait_improve_mode()` evaluates to true.
- `computation.__postponed_ok_messages__` equals an empty list.
- The neighbor-value mapping of `computation` equals `{'v2': 1}`.
- `computation._my_improve` equals `1`.
- `computation._can_move` evaluates to true.
- `computation._new_value` equals `1`.
- `computation.message_sender` is called exactly once with `'v1', 'v2', DbaImproveMessage(1, 1, 0), None, None`.

### [`test_improve_message_received_outside_improve_mode_is_postponed`](test_algorithms_dba.py#L424)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_dba_computation(v1, [c1])` in `computation`, sets `computation._mode` to `'ok'`, and calls `computation._on_improve_msg('v2', DbaImproveMessage(1, 1, 0), None)`.

Checks that `computation._neighbors_improvements` equals an empty mapping and `computation.__postponed_improve_messages__` equals `[('v2', DbaImproveMessage(1, 1, 0))]`.

### [`test_postponed_improve_message_is_processed_in_improve_mode`](test_algorithms_dba.py#L441)

Captures `_dba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0)`, calls `computation.__postponed_improve_messages__.append(('v2', DbaImproveMessage(0, 1, 0)))`, and calls `computation._go_to_wait_improve_mode()`.

The test checks the following.

- `computation._in_wait_ok_mode()` evaluates to true.
- `computation.__postponed_improve_messages__` equals an empty list.
- `computation._neighbors_improvements` equals an empty mapping.
- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `0`.
- `computation.message_sender` is called exactly once with `'v1', 'v2', DbaOkMessage(1), None, None`.

### [`test_equal_improvement_tie_break_prevents_larger_name_from_moving`](test_algorithms_dba.py#L471)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_dba_computation(v2, [c1])` in `computation`, calls `computation.value_selection(0)`, and calls `computation._on_improve_msg('v1', DbaImproveMessage(1, 1, 0), None)`.

The test checks the following.

- `computation._in_wait_ok_mode()` evaluates to true.
- `computation._can_move` evaluates to false.
- The selected value of `computation` equals `0`.
- `computation.message_sender` is called exactly once with `'v2', 'v1', DbaOkMessage(0), None, None`.

### [`test_equal_improvement_tie_break_uses_natural_name_order`](test_algorithms_dba.py#L497)

Creates `v10` with `Variable('v10', [0, 1])`, captures `_dba_computation(v10, [c1])` in `computation`, calls `computation.value_selection(0)`, and calls `computation._on_improve_msg('v2', DbaImproveMessage(1, 1, 0), None)`.

The test checks the following.

- `computation._in_wait_ok_mode()` evaluates to true.
- `computation._can_move` evaluates to false.
- The selected value of `computation` equals `0`.
- `computation.message_sender` is called exactly once with `'v10', 'v2', DbaOkMessage(0), None, None`.

### [`test_send_ok_increases_weights_in_quasi_local_minimum`](test_algorithms_dba.py#L523)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_dba_computation(v1, [c1])` in `computation`, calls `computation.value_selection(0)`, and calls `computation._send_ok()`.

Checks that `computation.__violation_weights__` equals `{(0, (0, 0)): 2}` and `computation.message_sender` is called exactly once with `'v1', 'v2', DbaOkMessage(0), None, None`.

### [`test_send_ok_finishes_when_consistent_for_max_distance`](test_algorithms_dba.py#L544)

Creates `v2` with `Variable('v2', [0, 1])`, captures `_dba_computation(v1, [c1], params={'max_distance': 1})` in `computation`, calls `computation.value_selection(0)`, and calls `computation._send_ok()`.

The test checks the following.

- The optimization direction of `computation` equals `'finished'`.
- `computation.is_running` evaluates to false.
- `computation._termination_counter` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `computation.message_sender` is called exactly once with `'v1', 'v2', DbaEndMessage(), None, None`.

### [`test_improve_message_finish_keeps_finished_mode_and_stops`](test_algorithms_dba.py#L566)

- Creates `v2` with `Variable('v2', [0, 1])`.
- Captures `_dba_computation(v1, [c1], params={'max_distance': 1})` in `computation`.
- Calls `computation.value_selection(0)`.
- Calls `computation._on_improve_msg('v2', DbaImproveMessage(0, 0, 0), None)`.

The test checks the following.

- The optimization direction of `computation` equals `'finished'`.
- `computation.is_running` evaluates to false.
- `computation._neighbors_improvements` equals an empty mapping.
- The neighbor-value mapping of `computation` equals an empty mapping.
- `computation.finished` is called exactly once with no arguments.
- `computation.message_sender` is called exactly once with `'v1', 'v2', DbaEndMessage(), None, None`.

### [`test_end_message_is_propagated_once`](test_algorithms_dba.py#L594)

Creates `v1` with `Variable('v1', [0, 1])`, creates `v2` with `Variable('v2', [0, 1])`, captures `_dba_computation(v1, [c1])` in `computation`, and calls `computation._on_end_msg('v2', DbaEndMessage(), None)`.
The test checks the following.

- The optimization direction of `computation` equals `'finished'`.
- `computation.is_running` evaluates to false.
- `computation.finished` is called exactly once with no arguments.
- `computation.message_sender` is called exactly once with `'v1', 'v2', DbaEndMessage(), None, None`.

Calls `computation._on_end_msg('v2', DbaEndMessage(), None)`.
Checks that `computation.message_sender` receives no calls and `computation.finished` receives no calls.
