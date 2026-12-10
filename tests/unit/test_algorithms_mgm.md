# MGM computations

Covers value and gain rounds, local cost changes, tie-breaking, and when an improving assignment is adopted. [test_algorithms_mgm.py](test_algorithms_mgm.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_mgm.py`.

## Tests

### [`test_build_computation_factory_creates_mgm_computation`](test_algorithms_mgm.py#L57)

Creates `variable` with `Variable('v1', [0, 1])` and captures `mgm.build_computation(_comp_def(variable, []))` in `computation`.

Checks that `computation` is an instance of `MgmComputation`, the name of `computation` equals `'v1'`, and `computation.variable` equals `variable`.

### [`test_computation_init_from_real_computation_def`](test_algorithms_mgm.py#L67)

- Creates `v1` with `Variable('v1', [0, 1])`.
- Creates `v2` with `Variable('v2', [0, 1])`.
- Captures `constraint_from_str('c1', 'abs(v1 - v2)', [v1, v2])` in `c1`.
- Creates `computation` with `MgmComputation(_comp_def(v1, [c1], params={'break_mode': 'random', 'stop_cycle': 5}))`.

The test checks the following.

- The name of `computation` equals `'v1'`.
- `computation.utilities` equals `[c1]`.
- `computation.neighbors` equals `{'v2'}`.
- `computation.break_mode` equals `'random'`.
- `computation.stop_cycle` equals `5`.
- The protocol state of `computation` equals `'starting'`.
- The neighbor-value mapping of `computation` equals an empty mapping.
- `computation._neighbors_gains` equals an empty mapping.

### [`test_communication_load`](test_algorithms_mgm.py#L86)

Creates `v` with `Variable('v1', list(range(10)))` and creates `var_node` with `VariableComputationNode(v, [])`.

Checks that `mgm.UNIT_SIZE + mgm.HEADER_SIZE` equals `mgm.communication_load(var_node, 'f1')`.

### [`test_memory_footprint_estimate_one_constraint`](test_algorithms_mgm.py#L93)

- Creates `v2` with `Variable('v2', list(range(10)))`.
- Creates `v3` with `Variable('v3', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 + v2 == v3', [v1, v2, v3])` in `c1`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1])`.

Checks that `mgm.memory_footprint_estimate(v1_node)` equals `mgm.UNIT_SIZE * 2`.

### [`test_memory_footprint_estimate_two_constraints`](test_algorithms_mgm.py#L104)

- Captures `constraint_from_str('c1', ' v1 == v2', [v1, v2])` in `c1`.
- Captures `constraint_from_str('c2', ' v1 == v3', [v1, v3])` in `c2`.
- Captures `constraint_from_str('c3', ' v1 == v4', [v1, v4])` in `c3`.
- Creates `v1_node` with `VariableComputationNode(v1, [c1, c2, c3])`.

Checks that `mgm.memory_footprint_estimate(v1_node)` equals `mgm.UNIT_SIZE * 3`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_mgm.py#L118)

- Creates `v1` with `Variable('v1', list(range(10)))`.
- Creates `v10` with `Variable('v10', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 == v10', [v1, v10])` in `c1`.
- Creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `mgm.memory_footprint_estimate(v10_node)` equals `mgm.UNIT_SIZE`.

### [`test_mgm_value_message_properties`](test_algorithms_mgm.py#L127)

Creates `message` with `MgmValueMessage(3)`.

The test checks the following.

- The type of `message` equals `'mgm_value'`.
- `message.value` equals `3`.
- The size of `message` equals `1`.
- `str(message)` equals `'MgmValueMessage(3)'`.
- `repr(message)` equals `'MgmValueMessage(3)'`.
- `message` equals `MgmValueMessage(3)`.
- `message` differs from `MgmValueMessage(4)`.
- `message` differs from `object()`.

### [`test_mgm_gain_message_properties`](test_algorithms_mgm.py#L140)

Creates `message` with `MgmGainMessage(5, 0.4)`.

The test checks the following.

- The type of `message` equals `'mgm_gain'`.
- `message.value` equals `5`.
- `message.random_nb` equals `0.4`.
- The size of `message` equals `1`.
- `str(message)` equals `'MgmGainMessage(5)'`.
- `repr(message)` equals `'MgmGainMessage(5)'`.
- `message` equals `MgmGainMessage(5, 0.9)`.
- `message` differs from `MgmGainMessage(4, 0.4)`.
- `message` differs from `object()`.

### [`test_start_without_neighbors_selects_optimal_variable_cost_and_finishes`](test_algorithms_mgm.py#L154)

Creates `variable` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: abs(value - 1))`, creates `computation` with `MgmComputation(_comp_def(variable, []))`, and calls `computation.start()`.

Checks that the selected value of `computation` equals `1`, the current cost of `computation` equals `0`, and `computation.finished` is called exactly once with no arguments.

### [`test_start_with_neighbors_sends_initial_value`](test_algorithms_mgm.py#L166)

Creates `v1` with `Variable('v1', [0, 1], initial_value=0)`, creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1]))`, and calls `computation.start()`.

The test checks the following.

- The selected value of `computation` equals `0`.
- The current cost of `computation` is `None`.
- The protocol state of `computation` equals `'values'`.
- `computation.cycle_count` equals `1`.
- `message_sender` is called exactly once with `'v1', 'v2', MgmValueMessage(0), None, None`.

### [`test_value_message_is_postponed_outside_value_state`](test_algorithms_mgm.py#L185)

Captures `_mgm_computation_with_two_neighbors()` in `computation`, creates `message` with `MgmValueMessage(2)`, sets `computation._state` to `'gain'`, and calls `computation._on_value_msg('v2', message, None)`.

Checks that the neighbor-value mapping of `computation` equals an empty mapping and `computation.__postponed_value_messages__` equals `[('v2', message)]`.

### [`test_gain_message_is_postponed_outside_gain_state`](test_algorithms_mgm.py#L196)

Captures `_mgm_computation_with_two_neighbors()` in `computation`, creates `message` with `MgmGainMessage(2)`, sets `computation._state` to `'values'`, and calls `computation._on_gain_msg('v2', message, None)`.

Checks that `computation._neighbors_gains` equals an empty mapping and `computation.__postponed_gain_messages__` equals `[('v2', message)]`.

### [`test_wait_for_gains_processes_postponed_gain_messages`](test_algorithms_mgm.py#L207)

Captures `_mgm_computation_with_two_neighbors()` in `computation`, creates `message` with `MgmGainMessage(2, 0.4)`, calls `computation.__postponed_gain_messages__.append(('v2', message))`, and calls `computation._wait_for_gains()`.

Checks that the protocol state of `computation` equals `'gain'`, `computation._neighbors_gains` equals `{'v2': (2, 0.4)}`, and `computation.__postponed_gain_messages__` equals an empty list.

### [`test_wait_for_values_sends_value_and_processes_postponed_value_messages`](test_algorithms_mgm.py#L219)

Captures `_mgm_computation_with_two_neighbors()` in `computation`, calls `computation.value_selection(3, 0)`, calls `computation.__postponed_value_messages__.append(('v2', message))`, and calls `computation._wait_for_values()`.
Checks that the protocol state of `computation` equals `'values'`, the neighbor-value mapping of `computation` equals `{'v2': 2}`, and `computation.__postponed_value_messages__` equals an empty list.

Creates `expected_message` with `MgmValueMessage(3)`.
Checks that the call count of `message_sender` equals `2` and `message_sender` receives `[call('v1', 'v2', expected_message, None, None), call('v1', 'v3', expected_message, None, None)]` in any order.

### [`test_value_messages_compute_gain_and_send_gain`](test_algorithms_mgm.py#L243)

Creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1]))`, calls `computation.value_selection(0, None)`, and calls `computation._handle_value_message('v2', MgmValueMessage(1))`.

The test checks the following.

- The current cost of `computation` equals `1`.
- `computation._gain` equals `1`.
- `computation._new_value` equals `1`.
- `computation.random_nb` equals `0.4`.
- The protocol state of `computation` equals `'gain'`.
- `message_sender` is called exactly once with `'v1', 'v2', MgmGainMessage(1, 0.4), None, None`.

### [`test_compute_best_value_uses_candidate_variable_cost`](test_algorithms_mgm.py#L268)

Captures `constraint_from_str('c1', '0 * v1 + 0 * v2', [v1, v2])` in `c1`, calls `computation.value_selection(0, 10)`, sets `computation._neighbors_values` to `{'v2': 0}`, and captures `computation._compute_best_value()` in `(values, cost)`.

Checks that `values` equals `[1]` and `cost` equals `0`.

### [`test_value_messages_compute_negative_gain_in_max_mode`](test_algorithms_mgm.py#L282)

Creates `v2` with `Variable('v2', [0])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1], mode='max'))`, calls `computation.value_selection(0, None)`, and calls `computation._handle_value_message('v2', MgmValueMessage(0))`.

The test checks the following.

- The current cost of `computation` equals `0`.
- `computation._gain` equals `-1`.
- `computation._new_value` equals `1`.
- The protocol state of `computation` equals `'gain'`.
- `message_sender` is called exactly once with `'v1', 'v2', MgmGainMessage(-1, 0.3), None, None`.

### [`test_gain_message_applies_better_min_gain_and_sends_next_value`](test_algorithms_mgm.py#L306)

Creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1]))`, calls `computation.value_selection(0, 5)`, and calls `computation._handle_gain_message('v2', MgmGainMessage(2))`.

The test checks the following.

- The selected value of `computation` equals `1`.
- The current cost of `computation` equals `2`.
- The protocol state of `computation` equals `'values'`.
- The neighbor-value mapping of `computation` equals an empty mapping.
- `computation._neighbors_gains` equals an empty mapping.
- `message_sender` is called exactly once with `'v1', 'v2', MgmValueMessage(1), None, None`.

### [`test_gain_message_keeps_value_when_neighbor_has_better_min_gain`](test_algorithms_mgm.py#L330)

Creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1]))`, calls `computation.value_selection(0, 5)`, and calls `computation._handle_gain_message('v2', MgmGainMessage(3))`.

Checks that the selected value of `computation` equals `0`, the current cost of `computation` equals `5`, and `message_sender` is called exactly once with `'v1', 'v2', MgmValueMessage(0), None, None`.

### [`test_lexicographic_tie_break_allows_only_first_equal_gain_neighbor`](test_algorithms_mgm.py#L351)

Calls `first.value_selection(0, 5)`, calls `second.value_selection(0, 5)`, calls `first._handle_gain_message('v2', MgmGainMessage(3))`, and calls `second._handle_gain_message('v1', MgmGainMessage(3))`.

The test checks the following.

- The selected value of `first` equals `1`.
- The current cost of `first` equals `2`.
- The selected value of `second` equals `0`.
- The current cost of `second` equals `5`.

### [`test_gain_message_applies_better_max_gain_and_sends_next_value`](test_algorithms_mgm.py#L379)

Creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1], mode='max'))`, calls `computation.value_selection(0, 1)`, and calls `computation._handle_gain_message('v2', MgmGainMessage(-2))`.

Checks that the selected value of `computation` equals `1`, the current cost of `computation` equals `5`, and `message_sender` is called exactly once with `'v1', 'v2', MgmValueMessage(1), None, None`.

### [`test_send_value_sends_initial_value_before_stop_cycle`](test_algorithms_mgm.py#L400)

Creates `v2` with `Variable('v2', [0, 1])`, creates `computation` with `MgmComputation(_comp_def(v1, [c1], params={'stop_cycle': 1}))`, calls `computation.value_selection(0, 0)`, and captures `computation._send_value()` in `sent`.

The test checks the following.

- `sent` is the same object as `True`.
- `computation.cycle_count` equals `1`.
- `computation.finished` receives no calls.
- `message_sender` is called exactly once with `'v1', 'v2', MgmValueMessage(0), None, None`.

### [`test_send_value_stops_at_stop_cycle_without_posting`](test_algorithms_mgm.py#L420)

Creates `computation` with `MgmComputation(_comp_def(v1, [c1], params={'stop_cycle': 1}))`, calls `computation.value_selection(0, 0)`, calls `computation.new_cycle()`, and captures `computation._send_value()` in `sent`.

The test checks the following.

- `sent` is the same object as `False`.
- `computation.cycle_count` equals `1`.
- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `message_sender` receives no calls.

### [`test_wait_for_values_does_not_process_postponed_messages_after_stop_cycle`](test_algorithms_mgm.py#L441)

Calls `computation.value_selection(0, 0)`, calls `computation.new_cycle()`, calls `computation.__postponed_value_messages__.append(('v2', MgmValueMessage(1)))`, and calls `computation._wait_for_values()`.

The test checks the following.

- `computation.finished` is called exactly once with no arguments.
- `computation.stop` is called exactly once with no arguments.
- `computation._handle_value_message` receives no calls.
- `message_sender` receives no calls.

### [`test_random_break_mode_uses_random_numbers`](test_algorithms_mgm.py#L463)

Creates `computation` with `MgmComputation(comp_def)`, calls `computation.value_selection(0, 10)`, sets `computation._random_nb` to `0.1`, and calls `computation._break_ties(5)`.

Checks that the selected value of `computation` equals `1`.
