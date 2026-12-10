# ADSA computations

Covers asynchronous DSA setup, stored neighbor values, local move decisions, and when the computation stops. [test_algorithms_adsa.py](test_algorithms_adsa.py)

Run with `uv run python -m pytest tests/unit/test_algorithms_adsa.py`.

## Tests

### [`test_communication_load`](test_algorithms_adsa.py#L54)

Creates `v` with `Variable('v1', list(range(10)))`, creates `var_node` with `VariableComputationNode(v, [])`, and sets `expected` from `adsa.UNIT_SIZE + adsa.HEADER_SIZE`.

Checks that `adsa.communication_load(var_node, 'f1')` equals `expected` and `adsa.communication_load(var_node, 'another_neighbor')` equals `expected`.

### [`test_memory_footprint_estimate_uses_exact_variable_names`](test_algorithms_adsa.py#L62)

- Creates `v1` with `Variable('v1', list(range(10)))`.
- Creates `v10` with `Variable('v10', list(range(10)))`.
- Captures `constraint_from_str('c1', ' v1 == v10', [v1, v10])` in `c1`.
- Creates `v10_node` with `VariableComputationNode(v10, [c1])`.

Checks that `set(v10_node.neighbors)` equals `{'v1'}` and `adsa.memory_footprint_estimate(v10_node)` equals `adsa.UNIT_SIZE`.

### [`test_footprint_on_computation_object`](test_algorithms_adsa.py#L72)

Creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`, captures `constraint_from_str('c1', '0 if v1 == v2 else 1', [v1, v2])` in `c1`, captures `_computation(v1, [c1])` in `computation`, and replaces `adsa.UNIT_SIZE` with `1`.

Checks that `computation.footprint()` equals `1`.

### [`test_build_computation_default_params`](test_algorithms_adsa.py#L83)

Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])` and captures `_computation(v1, [])` in `computation`.

The test checks the following.

- `computation.mode` equals `'min'`.
- `computation.variant` equals `'B'`.
- `computation.period` equals `0.5`.
- `computation.probability` equals `0.7`.
- `computation.constraints` equals an empty list.
- `computation.current_assignment` equals an empty mapping.
- `computation.best_constraints_costs` equals an empty mapping.

### [`test_build_computation_factory_with_custom_params`](test_algorithms_adsa.py#L96)

- Creates `v1` with `Variable('v1', [0, 1, 2])`.
- Creates `node` with `VariableComputationNode(v1, [])`.
- Creates `comp_def` with `ComputationDef(node, AlgorithmDef.build_with_default_param('adsa', params={'variant': 'C', 'probability': 0.25, 'period': 1.5}, mode='max'))`.
- Captures `adsa.build_computation(comp_def)` in `computation`.

The test checks the following.

- `computation` is an instance of `ADsaComputation`.
- `computation.mode` equals `'max'`.
- `computation.variant` equals `'C'`.
- `computation.probability` equals `0.25`.
- `computation.period` equals `1.5`.

### [`test_adsa_message_properties`](test_algorithms_adsa.py#L117)

Creates `message` with `ADsaMessage(3)`.

The test checks the following.

- The type of `message` equals `'adsa_value'`.
- `message.value` equals `3`.
- The size of `message` equals `0`.
- `str(message)` equals `'adsa_value(value: 3)'`.
- `repr(message)` equals `'adsa_value(value: 3)'`.
- `message` equals `ADsaMessage(3)`.
- `message` differs from `ADsaMessage(4)`.

### [`test_find_best_values_preserves_assignment`](test_algorithms_adsa.py#L129)

Creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`, captures `_computation(v1, [c1])` in `computation`, sets `assignment` to `{'v2': 3}`, and captures `computation.find_best_values(assignment)` in `(best_values, best_cost)`.

Checks that `best_values` equals `[3]`, `best_cost` equals `0`, and `assignment` equals `{'v2': 3}`.

### [`test_find_best_values_max_mode_keeps_all_best_values`](test_algorithms_adsa.py#L147)

- Creates `v1` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: value)`.
- Creates `unary` with `UnaryFunctionRelation('cost', v1, lambda value: [1, 3, 2][value])`.
- Captures `_computation(v1, [unary], mode='max')` in `computation`.
- Captures `computation.find_best_values({})` in `(best_values, best_cost)`.

Checks that `best_values` equals `[1, 2]` and `best_cost` equals `4`.

### [`test_on_value_message_updates_current_assignment`](test_algorithms_adsa.py#L158)

Creates `v1` with `Variable('v1', [0, 1])`, captures `_computation(v1, [])` in `computation`, and calls `computation._on_value_msg('v2', ADsaMessage(1), None)`.

Checks that `computation.current_assignment` equals `{'v2': 1}`.

### [`test_tick_waiting_for_neighbors_does_not_write_to_stdout`](test_algorithms_adsa.py#L167)

Captures `_computation(v1, [c1])` in `computation`, calls `computation.value_selection(1)`, calls `computation.tick()`, and captures `capsys.readouterr()` in `captured`.

Checks that `captured.out` equals `''`.

### [`test_tick_waiting_for_neighbors_reposts_current_value`](test_algorithms_adsa.py#L185)

Captures `_computation(v1, [c1])` in `computation`, calls `computation.value_selection(2)`, calls `computation.tick()`, and creates `expected_message` with `ADsaMessage(2)`.

Checks that `computation.message_sender` receives `[call('v1', 'v2', expected_message, None, None), call('v1', 'v3', expected_message, None, None)]` in any order.

### [`test_tick_does_not_post_while_paused`](test_algorithms_adsa.py#L211)

Captures `_computation(v1, [c1])` in `computation`, calls `computation.value_selection(2)`, calls `computation.pause()`, and calls `computation.tick()`.

Checks that `computation.message_sender` receives no calls and `computation._paused_messages_post` equals an empty list.

### [`test_resume_drops_pending_messages`](test_algorithms_adsa.py#L231)

Calls `computation.pause()`, calls `computation._paused_messages_post.append(('v2', ADsaMessage(1), None, None))`, calls `computation._paused_messages_recv.append(('v2', ADsaMessage(0), 0))`, and calls `computation.pause(False)`.

Checks that `computation._paused_messages_post` equals an empty list, `computation._paused_messages_recv` equals an empty list, and `computation.message_sender` receives no calls.

### [`test_delayed_start_selects_optimal_value_without_neighbors`](test_algorithms_adsa.py#L252)

Creates `v1` with `VariableWithCostFunc('v1', [0, 1, 2], lambda value: abs(value - 2))`, captures `_computation(v1, [])` in `computation`, captures `object()` in `computation._start_handle`, and calls `computation.delayed_start()`.

Checks that the selected value of `computation` equals `2` and the current cost of `computation` equals `0`.

### [`test_delayed_start_with_neighbors_schedules_tick_and_sends_initial_value`](test_algorithms_adsa.py#L266)

Creates `v3` with `Variable('v3', [0, 1, 2])`, captures `_computation(v1, [c1], params={'period': 0.2})` in `computation`, sets `computation._start_handle` to `'start-handle'`, and calls `computation.delayed_start()`.
The test checks the following.

- `computation._start_handle` is `None`.
- `computation._tick_handle` equals `'tick-handle'`.
- `computation.remove_periodic_action` is called exactly once with `'start-handle'`.
- `computation.add_periodic_action` is called exactly once with `0.2, computation.tick`.

Creates `expected_message` with `ADsaMessage(computation.current_value)`.
Checks that `computation.message_sender` receives `[call('v1', 'v2', expected_message, None, None), call('v1', 'v3', expected_message, None, None)]` in any order.

### [`test_tick_current_cost_includes_variable_cost`](test_algorithms_adsa.py#L297)

Captures `_computation(v1, [c1], params={'variant': 'A', 'probability': 1.0})` in `computation`, sets `computation.current_assignment['v2']` to `0`, calls `computation.value_selection(2)`, and calls `computation.tick()`.

Checks that the selected value of `computation` equals `0` and the current cost of `computation` equals `0`.

### [`test_variant_a_only_changes_on_positive_delta`](test_algorithms_adsa.py#L316)

Creates `v1` with `Variable('v1', [0, 1, 2])`, captures `_computation(v1, [], params={'variant': 'A'})` in `computation`, calls `computation.variant_a(0, 1, [1])`, and calls `computation.variant_a(2, 3, [2])`.

Checks that `computation.probabilistic_change` is called exactly once with `3, [2]`.

### [`test_variant_b_equal_cost_changes_when_constraint_is_violated`](test_algorithms_adsa.py#L327)

Captures `_computation(v1, [], params={'variant': 'B'})` in `computation`, calls `computation.value_selection(1)`, sets `assignment` to `{'v1': 1, 'v2': 0}`, and calls `computation.variant_b(0, 5, best_values, assignment)`.

Checks that `computation.exists_violated_constraint` is called exactly once with `assignment` and `computation.probabilistic_change` is called exactly once with `5, [0]`.

### [`test_variant_b_equal_cost_stays_when_no_constraint_is_violated`](test_algorithms_adsa.py#L342)

Creates `v1` with `Variable('v1', [0, 1])`, captures `_computation(v1, [], params={'variant': 'B'})` in `computation`, and calls `computation.variant_b(0, 5, [0, 1], {'v1': 1, 'v2': 1})`.

Checks that `computation.exists_violated_constraint` is called exactly once and `computation.probabilistic_change` receives no calls.

### [`test_variant_c_equal_cost_attempts_sideways_move`](test_algorithms_adsa.py#L354)

Creates `v1` with `Variable('v1', [0, 1])`, captures `_computation(v1, [], params={'variant': 'C'})` in `computation`, calls `computation.value_selection(1)`, and calls `computation.variant_c(0, 5, [0, 1])`.

Checks that `computation.probabilistic_change` is called exactly once with `5, [0]`.

### [`test_probabilistic_change_respects_threshold`](test_algorithms_adsa.py#L365)

Captures `_computation(v1, [], params={'probability': 0.5})` in `computation`, makes `adsa.random.choice` return `values[-1]`, makes `adsa.random.random` return `0.4`, and calls `computation.probabilistic_change(12, [1, 2])`.
Checks that the selected value of `computation` equals `2` and the current cost of `computation` equals `12`.

Calls `computation.value_selection(0, 0)`, makes `adsa.random.random` return `0.6`, and calls `computation.probabilistic_change(12, [1, 2])`.
Checks that the selected value of `computation` equals `0` and the current cost of `computation` equals `0`.

### [`test_exists_violated_constraint_can_reuse_full_assignment`](test_algorithms_adsa.py#L385)

Creates `v1` with `Variable('v1', [0, 1, 2, 3, 4])`, creates `v2` with `Variable('v2', [0, 1, 2, 3, 4])`, captures `_computation(v1, [c1], params={'variant': 'B'})` in `computation`, and calls `computation.value_selection(1)`.

Checks that `computation.exists_violated_constraint()` evaluates to false and `computation.exists_violated_constraint({'v1': 1, 'v2': 0})` evaluates to true.
